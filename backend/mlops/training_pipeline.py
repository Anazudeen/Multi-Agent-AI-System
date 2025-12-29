# backend/mlops/training_pipeline.py --Defines training workflow and integrates MLflow tracking + registry.

import mlflow
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.linear_model import LinearRegression
import pandas as pd

from .mlflow_tracking import MLFlowTracker
from .model_registry import ModelRegistry

class TrainingPipeline:
    """
    Example ML training pipeline with MLflow integration.
    Suitable for extension to RAG, recommendation models, classifiers, etc.
    """

    def __init__(self, experiment_name: str, model_name: str):
        self.tracker = MLFlowTracker(experiment_name)
        self.registry = ModelRegistry(model_name)

    def run(self, dataset_path: str):
        """
        Load dataset → train → evaluate → log → register model.
        """
        with self.tracker.start_run(run_name="training_run"):

            # Load dataset
            df = pd.read_csv(dataset_path)
            X = df.drop("target", axis=1)
            y = df["target"]

            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

            model = LinearRegression()
            model.fit(X_train, y_train)

            # Evaluate
            preds = model.predict(X_test)
            mse = mean_squared_error(y_test, preds)

            # Logging
            self.tracker.log_params(model.get_params())
            self.tracker.log_metrics({"mse": mse})

            # Save model locally + MLflow
            mlflow_log = "trained_model"
            import joblib
            joblib.dump(model, f"{mlflow_log}.pkl")

            self.tracker.log_artifact(f"{mlflow_log}.pkl")
            self.tracker.log_model(model)

            # Register model
            model_uri = mlflow.active_run().info.artifact_uri + "/model"
            result = self.registry.register_model(model_uri)

            return {
                "metrics": {"mse": mse},
                "model_version": result.version if result else None
            }
