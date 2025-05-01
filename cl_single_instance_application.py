# This Python file uses the following encoding: utf-8
import sys, zmq, threading

import PySide6.QtWidgets as QtWidgets

from cl_main_window import CL_main_window
from cl_lock import CL_lock

LOCK_NAME   = 'crosslauncher'
SOCKET_PORT = 6969

if __name__ == "__main__":
    lock = CL_lock(LOCK_NAME)

    if lock.is_locked():
        print('CL_sia.run: Lock file is locked.')

        try:
            print('CL_sia.run: Attempting to connect to zmq server...')
            context = zmq.Context()
            socket = context.socket(zmq.REQ)
            socket.connect(f'tcp://localhost:{SOCKET_PORT}')
            socket.send_string('SHOW')
            print('CL_sia.run: Waiting for server ACK...')
            socket.recv()
            print('CL_sia.run: ACK received, terminating.')
            socket.close()
            context.term()
            sys.exit(0)

        except zmq.ZMQError:
            print('CL_sia.run: Could not connect to zmq server.')
            sys.exit(-1)

    else:
        print('CL_sia.run: Lock file is not locked, acquiring.')
        lock.lock()

        try:
            app = QtWidgets.QApplication(sys.argv)
            main_window = CL_main_window()

            def start_server():
                context = zmq.Context()
                socket = context.socket(zmq.REP)
                socket.bind(f'tcp://*:{SOCKET_PORT}')

                print('zmq server: Starting...')

                while True:
                    print('zmq server: Waiting for requests...')
                    message = socket.recv_string()
                    if message == 'SHOW':
                        print('zmq server: Received SHOW.')
                        main_window.show()
                        socket.send_string('ACK')
                        print('zmq server: ACK sent.')

            print('CL_sia.run: Starting zmq server...')
            server_thread = threading.Thread(target=start_server)
            server_thread.daemon = True
            server_thread.start()

            status = app.exec()

            print('CL_sia.run: Application has terminated, releasing lock.')
            lock.unlock()

            sys.exit(status)

        except:
            print('CL_sia.run: An error occurred, releasing lock.')
            lock.unlock()
            sys.exit(-1)