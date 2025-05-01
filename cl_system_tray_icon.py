# This Python file uses the following encoding: utf-8
from PySide6 import QtWidgets
from PySide6 import QtCore
from PySide6 import QtGui

class CL_system_tray_icon(QtWidgets.QSystemTrayIcon):
    def __init__(self, icon, show_window_function, reload_config_function, parent=None):
        super().__init__(icon, parent)

        # Create a menu
        menu = QtWidgets.QMenu(parent)

        # Create actions
        show_action   = QtGui.QAction("Show", self)
        reload_action = QtGui.QAction("Reload config", self)
        exit_action   = QtGui.QAction("Exit", self)

        # Add actions to the menu
        menu.addAction(show_action)
        menu.addAction(reload_action)
        menu.addSeparator()
        menu.addAction(exit_action)

        # Connect actions to slots
        show_action.triggered.connect(show_window_function)
        reload_action.triggered.connect(reload_config_function)
        exit_action.triggered.connect(QtWidgets.QApplication.quit)

        # Set the context menu
        self.setContextMenu(menu)

        self.activated.connect(show_window_function)

        # Show the system tray icon
        self.show()