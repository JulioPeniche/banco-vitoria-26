from datetime import datetime, timezone

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


with DAG(
    dag_id="banco_vitoria_pipeline",
    description="Pipeline de dados Banco Vitória/26 - RAW, Silver e Gold",
    start_date=datetime(2026, 12, 2, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    tags=["banco-vitoria", "data-engineering"],
) as dag:

    check_raw_files = BashOperator(
        task_id="check_raw_files",
        bash_command="""
        for file in agencias clientes colaboradores colaborador_agencia contas propostas_credito transacoes; do
            test -f "/opt/airflow/data/raw/${file}.csv" || exit 1
        done
        echo "Os 7 arquivos RAW foram encontrados."
        """,
    )

    transform_silver = BashOperator(
        task_id="transform_silver",
        bash_command="python /opt/airflow/scripts/transform_silver.py",
    )

    transform_gold = BashOperator(
        task_id="transform_gold",
        bash_command="python /opt/airflow/scripts/transform_gold.py",
    )

    load_postgres = BashOperator(
        task_id="load_postgres",
        bash_command="python /opt/airflow/scripts/load_postgres.py",
    )




    check_raw_files >> transform_silver >> transform_gold >> load_postgres
    