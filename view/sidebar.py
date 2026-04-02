from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QSpinBox, QAbstractSpinBox,
    QComboBox
)
from PyQt5.QtCore import pyqtSignal

class MySideBar(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("SideBar")

        layout = QVBoxLayout(self)
        layout.setSpacing(12)

        # 🔹 Sección archivos
        self.file_section = FileSectionWidget()
        self.hyperparameter_section = HyperparametersWidget()
        self.action_section = ActionButtonsWidget()

        layout.addWidget(self.file_section)
        layout.addWidget(self.hyperparameter_section)
        layout.addWidget(self.action_section)

        # 🔹 Empuja todo hacia arriba
        layout.addStretch()


class FileSectionWidget(QWidget):

    file_selected = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.csv_path = None

        layout = QVBoxLayout(self)
        layout.setSpacing(6)

        self.label = QLabel("Data")
        self.button = QPushButton("Select a CSV file")
        self.path_label = QLabel("No file selected")

        layout.addWidget(self.label)
        layout.addWidget(self.button)
        layout.addWidget(self.path_label)

        self.initUI()

    def initUI(self):
        self.label.setObjectName("Title") 
        self.button.clicked.connect(self.openFile)

    def openFile(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Select CSV file",
            "",
            "CSV files (*.csv)"
        )

        if path:
            self.csv_path = path
            self.path_label.setText(path.split("/")[-1])
            self.file_selected.emit(path)

class HyperparametersWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.n_clusters_input = 3

        layout = QVBoxLayout(self)
        layout.setSpacing(6)

        self.label = QLabel("K-Means Hyperparameters")
        self.n_clusters = QSpinBox()
        self.init = QComboBox()
        self.n_init = QSpinBox()
        self.n_iter = QSpinBox()

        layout.addWidget(self.label)
        layout.addWidget(QLabel("Number of Clusters"))
        layout.addWidget(self.n_clusters)
        layout.addWidget(QLabel("Initializer"))
        layout.addWidget(self.init)
        layout.addWidget(QLabel("Number of initializations"))
        layout.addWidget(self.n_init)
        layout.addWidget(QLabel("Iterations"))
        layout.addWidget(self.n_iter)

        self.initUI()

    def initUI(self):
        self.label.setObjectName("Title")

        self.n_clusters.setRange(2, 50)
        self.n_clusters.setValue(self.n_clusters_input)

        self.init.addItems(['k-means++', 'random'])

        self.n_init.setRange(5,100)

        self.n_iter.setRange(100,1000)

    def get_params(self):
        return {
            "n_clusters": self.n_clusters.value(),
            "init": self.init.currentText(),
            "n_init": self.n_init.value(),
            "max_iter": self.n_iter.value()
        }


class ActionButtonsWidget(QWidget):

    test_k_requested = pyqtSignal()
    run_requested = pyqtSignal()
    export_requested = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.label = QLabel("Actions")

        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        self.test_k_btn = QPushButton("Optimal k tests")
        self.run_btn = QPushButton("Run")
        self.export_btn = QPushButton("Export Graph")

        layout.addWidget(self.label)
        layout.addWidget(self.test_k_btn)
        layout.addWidget(self.run_btn)
        layout.addWidget(self.export_btn)

        self.initUI()

    def initUI(self):
        self.label.setObjectName("Title")

        self.test_k_btn.setDisabled(True)
        self.run_btn.setDisabled(True)
        self.export_btn.setDisabled(True)

        self.test_k_btn.clicked.connect(self.test_k_requested.emit)
        self.run_btn.clicked.connect(self.run_requested.emit)
        self.export_btn.clicked.connect(self.export_requested.emit)

    