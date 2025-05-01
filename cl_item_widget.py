# This Python file uses the following encoding: utf-8
from PySide6 import QtWidgets
from PySide6 import QtCore
from PySide6 import QtGui

class CL_item_widget(QtWidgets.QFrame):
    def __init__(self, item, parent=None):
        super().__init__(parent)

        self.item = item

        self.setFixedHeight(50)
        item_layout = QtWidgets.QVBoxLayout(self)
        item_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeft)

        name_label = QtWidgets.QLabel(item.name)
        name_label.setStyleSheet('font-weight: bold;')
        item_layout.addWidget(name_label)

        tags_string = ''
        for tag in item.tags:
            tags_string += tag + ' '

        tags_label = QtWidgets.QLabel(tags_string)
        item_layout.addWidget(tags_label)
    
    def contextMenuEvent(self, event):
        # Create a menu
        menu = QtWidgets.QMenu(self)

        # Create actions
        action1 = QtGui.QAction("Action 1", self)
        action2 = QtGui.QAction("Action 2", self)
        action3 = QtGui.QAction("Action 3", self)

        # Add actions to the menu
        menu.addAction(action1)
        menu.addAction(action2)
        menu.addAction(action3)

        # Connect actions to slots (optional)
        action1.triggered.connect(lambda _: print('Action 1'))
        action2.triggered.connect(lambda _: print('Action 2'))
        action3.triggered.connect(lambda _: print('Action 3'))

        # Show the context menu
        menu.exec(event.globalPos())
    
