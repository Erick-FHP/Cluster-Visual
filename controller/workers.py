from PyQt5.QtCore import QObject, pyqtSignal

class OptimalKWorker(QObject):
    finished = pyqtSignal(list, list)
    error = pyqtSignal(str)

    def __init__(self, model, max_k):
        super().__init__()
        self.model = model
        self.max_k = max_k

    def run(self):
        try:
            sil, inertia = self.model.optimal_k_test(
                self.max_k,
            )

            self.finished.emit(sil, inertia)

        except Exception as e:
            self.error.emit(str(e))

class KMeansWorker(QObject):
    finished = pyqtSignal(object, object)  # X, labels

    def __init__(self, model, params):
        super().__init__()
        self.model = model
        self.params = params

    def run(self):
        X, labels = self.model.run_kmeans(self.params)
        self.finished.emit(X, labels)
