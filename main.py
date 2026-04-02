import sys
from PyQt5.QtWidgets import QApplication
from view.main_window import MyMainWindow
from controller.controller import ClusteringController
from model.model import ClusteringModel

if __name__ == '__main__':
    app = QApplication(sys.argv)
    with open("./style.qss") as f:
        app.setStyleSheet(f.read())
    window = MyMainWindow()
    model = ClusteringModel()
    controller =  ClusteringController(window, model)
    window.show()
    sys.exit(app.exec())