# This Python file uses the following encoding: utf-8
import os

import PySide6.QtWidgets as QtWidgets
import PySide6.QtCore as QtCore
import PySide6.QtGui as QtGui

from cl_item_model import CL_item_model
from cl_item_widget import CL_item_widget
from cl_system_tray_icon import CL_system_tray_icon

APP_NAME          = 'Crosslauncher'
ICON_PATH         = os.path.join(os.path.abspath(__file__), 'crosslauncher.png')
ITEMS_DIR         = os.path.join(os.path.expanduser('~'), 'crosslauncher/items')
CSV_DELIM = ';'

class CL_main_window(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.items = []
        self.load_config()

        self.selected_item = 0

        self.setMinimumWidth(800)
        self.setMinimumHeight(600)

        if os.path.isfile(ICON_PATH):
            self.icon = QtGui.QIcon(ICON_PATH)
        else:
            self.icon = QtGui.QIcon.fromTheme(QtGui.QIcon.ThemeIcon.EditFind)

        self.setWindowTitle(APP_NAME)
        self.setWindowIcon(self.icon)
        QtWidgets.QApplication.setWindowIcon(self.icon)

        # System tray stuff
        self.tray_icon = CL_system_tray_icon(self.icon, self.show, self.load_config, self)

        # Layout
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignHCenter)
        main_layout.setSpacing(10)
        self.setLayout(main_layout)

        # Search bar
        self.search_bar = QtWidgets.QLineEdit(self)
        self.search_bar.setPlaceholderText('Search...')
        self.search_bar.textChanged.connect(self.filter_items)
        self.search_bar.returnPressed.connect(self.execute_action)
        main_layout.addWidget(self.search_bar)

        # Scrollable area
        self.scroll_area = QtWidgets.QScrollArea(self)
        self.scroll_area.setWidgetResizable(True)
        main_layout.addWidget(self.scroll_area)

        # Container for items
        self.items_container = QtWidgets.QWidget()
        self.items_layout = QtWidgets.QVBoxLayout(self.items_container)
        self.items_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)
        self.scroll_area.setWidget(self.items_container)

        # Generate a widget for every entry
        self.item_widgets = []
        for item in self.items:
            item_widget = CL_item_widget(item)
            self.items_layout.addWidget(item_widget)
            self.item_widgets.append(item_widget)

        self.show()

    def closeEvent(self, event):
        if self.tray_icon.isVisible():
            print('Hiding window...')
            self.hide()
            event.ignore()

    def filter_items(self, text: str):
        if len(text) > 0 and text.find('*') == 0:
            text = text.removeprefix('*')
            for item_widget in self.item_widgets:
                visibility = False
                for tag in item_widget.item.tags:
                    if text.lower() in tag.lower():
                        visibility = True
                        break
                item_widget.setVisible(visibility)
        else:
            for item_widget in self.item_widgets:
                item_widget.setVisible(text.lower() in item_widget.item.name.lower())
    
    def execute_action(self):
        item = [x for x in self.item_widgets if x.isVisible()][self.selected_item].item
        print(f'Selected item {item.name}')

        if item.type == 'clipboard':
            print('Clipboard')
            QtGui.QGuiApplication.clipboard().setText(item.content)
            print(f'{item.content} copied to clipboard!')

        elif item.type == 'application':
            print('Application')
            tokens = item.content.split(',')
            QtCore.QProcess().startDetached(tokens[0], tokens[1:])
            print(f'Starting application...')
        
        self.search_bar.setText('')
        self.hide()

    def load_config(self):
        self.items.clear()
        for filepath in os.listdir(ITEMS_DIR):
            for line in open(os.path.join(ITEMS_DIR, filepath)).readlines():
                tokens = line.split(CSV_DELIM)

                self.items.append(CL_item_model(
                    name    = tokens[0],
                    tags    = tokens[1],
                    content = tokens[2],
                    type    = tokens[3].replace('\n', '')
                ))
