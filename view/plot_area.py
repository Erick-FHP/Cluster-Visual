from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import matplotlib.pyplot as plt

class PlotWidget(QWidget):

    def __init__(self):
        super().__init__()

        # 🔹 ID para estilos (QSS)
        self.setObjectName("PlotArea")

        # 🔹 Layout principal
        self.layout = QVBoxLayout(self)
        self.layout.setSpacing(0)

        self.img = QLabel()
        self.layout.addWidget(self.img)

        self.initUI()

    def initUI(self):
        self.img.setAlignment(Qt.AlignCenter)
        pixmap = QPixmap('./img/image_icon.png')
        self.img.setPixmap(pixmap)

    def plot_optimal_k(self, sil_scores, inertia_scores):
        fig, axes = plt.subplots(2, 1, figsize=(8, 6))

        axes[0].plot(range(2, len(sil_scores) + 2), sil_scores)
        axes[0].set_title("Silhouette score")

        axes[1].plot(range(2, len(inertia_scores) + 2), inertia_scores)
        axes[1].set_title("Inertia (Elbow)")

        plt.tight_layout()
        plt.savefig('./img/plot.png')
        pixmap = QPixmap('./img/plot.png')
        self.img.setPixmap(pixmap)

    def plot_clusters(self, X, labels):
        plt.clf()

        # 🔹 detectar si es DataFrame o array
        if hasattr(X, "iloc"):  # pandas
            x = X.iloc[:, 0]
            y = X.iloc[:, 1]
            xlabel = X.columns[0]
            ylabel = X.columns[1]
        else:  # numpy (ej: PCA)
            x = X[:, 0]
            y = X[:, 1]
            xlabel = "Component 1"
            ylabel = "Component 2"

        plt.scatter(x, y, c=labels)

        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title("K-Means Clusters")

        plt.tight_layout()
        plt.savefig('./img/plot.png')

        pixmap = QPixmap('./img/plot.png')
        self.img.setPixmap(pixmap)