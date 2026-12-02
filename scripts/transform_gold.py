import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
SILVER_DIR = BASE_DIR / "data" / "silver"
GOLD_DIR = BASE_DIR / "data" / "gold"

GOLD_DIR.mkdir(parents=True, exist_ok=True)


def load_silver(filename):
    return pd.read_csv(SILVER_DIR / filename)


# Dimensions
clientes = load_silver("clientes.csv")
clientes = clientes.drop(columns=["source_file"], errors="ignore")
clientes.to_csv(GOLD_DIR / "dim_clientes.csv", index=False)

agencias = load_silver("agencias.csv")
agencias = agencias.drop(columns=["source_file"], errors="ignore")
agencias.to_csv(GOLD_DIR / "dim_agencias.csv", index=False)

colaboradores = load_silver("colaboradores.csv")
colaboradores = colaboradores.drop(columns=["source_file"], errors="ignore")
colaboradores.to_csv(GOLD_DIR / "dim_colaboradores.csv", index=False)

contas = load_silver("contas.csv")
contas = contas.drop(columns=["source_file"], errors="ignore")
contas.to_csv(GOLD_DIR / "dim_contas.csv", index=False)


# Facts
transacoes = load_silver("transacoes.csv")
transacoes = transacoes.drop(columns=["source_file"], errors="ignore")
transacoes.to_csv(GOLD_DIR / "fato_transacoes.csv", index=False)

propostas = load_silver("propostas_credito.csv")
propostas = propostas.drop(columns=["source_file"], errors="ignore")
propostas.to_csv(GOLD_DIR / "fato_propostas_credito.csv", index=False)


print("Camada Gold criada com sucesso!")
print(f"Arquivos gerados: {len(list(GOLD_DIR.glob('*.csv')))}")
