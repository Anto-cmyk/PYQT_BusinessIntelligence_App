from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QStatusBar, QAction,
    QToolBar, QDockWidget, QTextEdit, QWidget, QVBoxLayout
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # --- Window setup ---
        self.setWindowTitle("Wamchart BI Software")
        self.resize(800, 500)
        self.setWindowIcon(QIcon("app_icon.png"))  # optional icon (must exist in path)

        # --- Central Widget ---
        central_widget = QWidget()
        layout = QVBoxLayout()
        label = QLabel("This is the central widget area")
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # --- Status Bar ---
        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)

        # --- Menu Bar ---
        menu_bar = self.menuBar()

        # Create menus
        file_menu = menu_bar.addMenu("File")
        help_menu = menu_bar.addMenu("Help")

        # Create actions
        exit_action = QAction(QIcon(), "Exit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)

        # Add actions to menus
        file_menu.addAction(exit_action)
        help_menu.addAction(about_action)

        # --- Toolbar ---
        toolbar = QToolBar("Main Toolbar")
        toolbar.addAction(exit_action)
        toolbar.addAction(about_action)
        self.addToolBar(Qt.TopToolBarArea, toolbar)

        # --- Dock Widget (optional side panel) ---
        dock = QDockWidget("Side Panel", self)
        dock_text = QTextEdit()
        dock_text.setPlaceholderText("Dock widget area (you can type here)")
        dock.setWidget(dock_text)
        self.addDockWidget(Qt.LeftDockWidgetArea, dock)

    def show_about(self):
        """Simple About info shown in the status bar"""
        self.statusBar().showMessage("This is a QMainWindow demo example!")


# Run app
app = QApplication([])
window = MainWindow()
window.show()
app.exec()

        
        
   