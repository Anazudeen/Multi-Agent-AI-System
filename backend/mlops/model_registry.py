# backend/mlops/model_registry.py --Manages model versioning using MLflow Model Registry.

import mlflow
import mlflow.pyfunc
from mlflow.exceptions import RestException

class ModelRegistry:
    """
    High-level registry handler for promoting, fetching, and versioning models.
    """

    def __init__(self, model_name: str):
        self.model_name = model_name
        self.client = mlflow.tracking.MlflowClient()

    def register_model(self, model_uri: str):
        """
        Register a new model version in MLflow registry.
        """
        try:
            result = self.client.create_model_version(
                name=self.model_name,
                source=model_uri,
                run_id=None
            )
            return result
        except RestException as e:
            print("Model registration failed:", e)
            return None

    def get_latest_version(self, stage: str = "None"):
        """
        Fetch latest model version by stage (e.g., None, Staging, Production).
        """
        versions = self.client.get_latest_versions(self.model_name, stages=[stage])
        return versions[0] if versions else None

    def transition_model_stage(self, version: int, stage: str):
        """
        Promote or demote model between Staging / Production.
        """
        return self.client.transition_model_version_stage(
            name=self.model_name,
            version=version,
            stage=stage
        )

    def load_model(self, stage: str = "Production"):
        """
        Load latest production model for inference.
        """
        version_info = self.get_latest_version(stage=stage)
        if not version_info:
            raise ValueError(f"No model available in stage '{stage}'.")

        model_uri = f"models:/{self.model_name}/{version_info.version}"
        return mlflow.pyfunc.load_model(model_uri)
