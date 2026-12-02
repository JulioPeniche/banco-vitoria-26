
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

BASE_DIR = Path(__file__).resolve().parents[1]
GOLD_DIR = BASE_DIR / "data" / "gold"

import os

DB_USER = "banco_vitoria"
DB_PASSWORD = os.getenv("BANCO_VITORIA_DB_PASSWORD")
DB_HOST = os.getenv("BANCO_VITORIA_DB_HOST", "localhost")

if not DB_PASSWORD:
    raise ValueError("Variável BANCO_VITORIA_DB_PASSWORD não configurada")
DB_PORT = "5432"
DB_NAME = "banco_vitoria"

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

TABLES = {
    "dim_agencias": "dim_agencias.csv",
    "dim_clientes": "dim_clientes.csv",
    "dim_colaboradores": "dim_colaboradores.csv",
    "dim_contas": "dim_contas.csv",
    "fato_propostas_credito": "fato_propostas_credito.csv",
    "fato_transacoes": "fato_transacoes.csv",
}


def main():
    engine = create_engine(DATABASE_URL)

    with engine.begin() as connection:
        for table, filename in TABLES.items():
            filepath = GOLD_DIR / filename
            df = pd.read_csv(filepath)

            df.to_sql(
                name=table,
                con=connection,
                schema="public",
                if_exists="replace",
                index=False,
                chunksize=5000,
                method="multi",
            )

            print(f"{table}: {len(df)} registros carregados")

    engine.dispose()
    print("Carga Gold para PostgreSQL concluída!")


if __name__ == "__main__":
    main()
