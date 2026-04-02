import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


class ClusteringModel:

    def load_csv(self, path):
        self.df = pd.read_csv(path)

        if 'y' in self.df.columns:
            self.df = self.df.drop(columns=['y'])

        self.numeric_df = self.df.select_dtypes(include='number')

        if self.numeric_df.shape[1] < 2:
            raise ValueError(
                "At least two numeric columns are required for clustering."
            )

        # 🔹 preparar scaler una sola vez
        self.scaler = StandardScaler()
        self.X_scaled = self.scaler.fit_transform(self.numeric_df)

    # 🔥 NUEVO
    def run_kmeans(self, params):
        km = KMeans(
            n_clusters=params["n_clusters"],
            init=params["init"],
            n_init=params["n_init"],
            max_iter=params["max_iter"],
            random_state=42
        )

        labels = km.fit_predict(self.X_scaled)

        return self.numeric_df, labels

    def optimal_k_test(self, max_k):
        sil_scores = []
        inertia_scores = []

        for k in range(2, max_k):
            km = KMeans(
                n_clusters=k,
                n_init=20,
                random_state=42
            )

            labels = km.fit_predict(self.X_scaled)

            sil_scores.append(
                silhouette_score(self.X_scaled, labels)
            )

            inertia_scores.append(km.inertia_)

        return sil_scores, inertia_scores