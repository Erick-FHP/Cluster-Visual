from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow, QListWidget, QDockWidget, QHBoxLayout, QMessageBox            
)
from view.sidebar import MySideBar
from view.plot_area import PlotWidget

class MyMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Cluster visualizer')
        self.setGeometry(200, 100, 1000, 600)

        self.resize(1000, 600)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        self.sidebar = MySideBar()
        self.plotarea = PlotWidget()

        layout.addWidget(self.sidebar, 1)
        layout.addWidget(self.plotarea, 3)
    
    def show_message(self, type, text):
        match type:
            case "Info": 
                QMessageBox.information(self, type, text)
            case "Error":
                QMessageBox.critical(self, type, text)

    def enable_actions(self, bool):
        self.sidebar.action_section.test_k_btn.setEnabled(bool)
        self.sidebar.action_section.run_btn.setEnabled(bool)
        self.sidebar.action_section.export_btn.setEnabled(bool)

    def show_progress(self, message="Working..."):
        self.progress_label.setText(message)
        self.progress_bar.setValue(0)
        self.progress_bar.show()


    def update_progress(self, value):
        self.progress_bar.setValue(value)

    def hide_progress(self):
        self.progress_bar.hide()


