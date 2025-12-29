# backend/mlops/mlflow_tracking.py --Handles MLflow experiment tracking, logging params/metrics/artifacts.

import mlflow
import mlflow.sklearn
import os
from datetime import datetime

class MLFlowTracker:
    """
    Wrapper around MLflow to simplify experiment logging.
    """

    def __init__(self, experiment_name: str = "default_experiment"):
        self.experiment_name = experiment_name
        mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5000"))
        mlflow.set_experiment(self.experiment_name)

    def start_run(self, run_name: str = None):
        return mlflow.start_run(run_name=run_name)

    def log_params(self, params: dict):
        mlflow.log_params(params)

    def log_metrics(self, metrics: dict):
        mlflow.log_metrics(metrics)

    def log_artifact(self, file_path: str):
        mlflow.log_artifact(file_path)

    def log_model(self, model, artifact_path="model"):
        mlflow.sklearn.log_model(model, artifact_path)

    def get_experiment_url(self):
        """
        Useful for dashboard links.
        """
        tracking_uri = mlflow.get_tracking_uri()
        return f"{tracking_uri}/#/experiments"
