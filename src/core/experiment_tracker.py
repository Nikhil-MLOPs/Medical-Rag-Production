import dagshub
import mlflow

def init_experiment_tracking():
    dagshub.init(
        repo_owner="Nikhil-MLOPs",
        repo_name="Medical-Rag-Production",
        mlflow=True,
    )

    mlflow.set_experiment("medical_rag_baseline")