import os

class CL_lock:
    def __init__(self, name: str):
        self.filepath = os.path.join(os.path.expanduser('~'), f'.{name}.lock')
    
    def is_locked(self):
        return os.path.isfile(self.filepath)

    def lock(self):
        if self.is_locked():
            print('CL_lock.lock: Lock is locked, cannot acquire!')
        else:
            # Create lock file
            open(self.filepath, 'w').close()
    
    def unlock(self):
        if self.is_locked():
            # Delete lock file
            os.remove(self.filepath)
            
if __name__ == '__main__':
    lock = CL_lock('testing')
    if lock.is_locked():
        print('Lock is locked!')
    else:
        lock.lock()
        input()
        lock.unlock()