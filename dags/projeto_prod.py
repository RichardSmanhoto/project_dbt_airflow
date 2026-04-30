from cosmos import DbtDag, ProjectConfig, ProfileConfig, ExecutionConfig
from datetime import datetime
import os


my_dag_dbt = DbtDag(
    dag_id="projeto_prod",
    project_config=ProjectConfig("/usr/local/airflow/dbt_producao"),
    profile_config=ProfileConfig(
        profile_name="dbt_producao",
        target_name="dev",
        profiles_yml_filepath="/usr/local/airflow/dbt_producao/profiles.yml"
    ),
    execution_config=ExecutionConfig(
        dbt_executable_path=f"{os.environ['AIRFLOW_HOME']}/.venv/bin/dbt",
    ),
    schedule="@daily",
    start_date=datetime(2026, 1, 1),
    catchup=False
)