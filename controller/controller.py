from controller.workers import OptimalKWorker, KMeansWorker
from PyQt5.QtCore import QThread
from PyQt5.QtWidgets import QFileDialog
from pathlib import Path
import shutil

class ClusteringController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

        self.csv_path = None

        self._connect_signals()

    def _connect_signals(self):
        self.view.sidebar.file_section.file_selected.connect(
            self.on_file_selected
        )
        self.view.sidebar.action_section.test_k_requested.connect(
            self.on_test_k_requested
        )
        self.view.sidebar.action_section.run_requested.connect(
            self.on_run_requested
        )
        self.view.sidebar.action_section.export_requested.connect(
            self.on_export_requested
        )

    def on_file_selected(self, path: str):
        self.csv_path = path

        try:
            self.model.load_csv(path)
            self.view.show_message("Info","CSV file successfully loaded")
            self.view.enable_actions(True)
        except Exception as e:
            self.csv_path = None
            self.view.show_message("Error", str(e))
            self.view.enable_actions(False)

    def on_test_k_requested(self):
        self.thread = QThread()
        self.worker = OptimalKWorker(self.model, max_k=10)
        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_optimal_k_finished)
        self.worker.finished.connect(self.thread.quit)

        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        self.thread.start()

    def on_optimal_k_finished(self, sil, inertia):
        self.view.plotarea.plot_optimal_k(sil, inertia)

    def on_run_requested(self):
        params = self.view.sidebar.hyperparameter_section.get_params()

        self.thread = QThread()
        self.worker = KMeansWorker(self.model, params)

        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_kmeans_finished)
        self.worker.finished.connect(self.thread.quit)

        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        self.thread.start()

    def on_kmeans_finished(self, X, labels):
        self.view.plotarea.plot_clusters(X, labels)
        self.view.show_message("Info", "K-Means completed")
    
    def on_export_requested(self):
        base = Path(__file__).resolve().parent
        origen = base.parent / 'img' /'plot.png'

        destino, _ = QFileDialog.getSaveFileName(
            self.view,
            "Save",
            "",
            "PNG (*.png);;All Files (*)"
        )

        if not destino:
            return

        shutil.copy(origen, destino)
        


