
from pathlib import Path
import pandas as pd

# Diretórios
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
SILVER_DIR = BASE_DIR / "data" / "silver"

SILVER_DIR.mkdir(parents=True, exist_ok=True)


def normalize_text(df):
    """Remove espaços desnecessários dos campos textuais."""
    for col in df.select_dtypes(include=["object", "str"]).columns:
        df[col] = df[col].str.strip()
    return df


def normalize_document(series):
    """Remove caracteres especiais de CPF/CNPJ."""
    return series.astype("string").str.replace(r"\D", "", regex=True)


def normalize_cep(series):
    """Padroniza CEP com oito dígitos."""
    return series.astype("string").str.replace(r"\D", "", regex=True).str.zfill(8)


def process_csv(filename, date_columns=None, document_columns=None,
                 cep_columns=None, numeric_columns=None):

    source = RAW_DIR / filename
    destination = SILVER_DIR / filename

    df = pd.read_csv(source, dtype=str)

    # Padronização textual
    df = normalize_text(df)

    # Documentos
    for col in document_columns or []:
        if col in df.columns:
            df[col] = normalize_document(df[col])

    # CEP
    for col in cep_columns or []:
        if col in df.columns:
            df[col] = normalize_cep(df[col])

    # Datas
    for col in date_columns or []:
        if col in df.columns:
            df[col] = pd.to_datetime(
                df[col].astype("string").str.strip(),
                format="mixed",
                errors="coerce",
                utc=True
            )

    # Valores numéricos
    for col in numeric_columns or []:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Rastreabilidade
    df["source_file"] = filename

    df.to_csv(destination, index=False)

    print(f"[OK] {filename}: {len(df)} registros processados")


def main():

    process_csv(
        "agencias.csv",
        date_columns=["data_abertura"]
    )

    process_csv(
        "clientes.csv",
        date_columns=["data_inclusao", "data_nascimento"],
        document_columns=["cpfcnpj"],
        cep_columns=["cep"]
    )

    process_csv("colaborador_agencia.csv")

    process_csv(
        "colaboradores.csv",
        date_columns=["data_nascimento"],
        document_columns=["cpf"],
        cep_columns=["cep"]
    )

    process_csv(
        "contas.csv",
        date_columns=["data_abertura", "data_ultimo_lancamento"],
        numeric_columns=["saldo_total", "saldo_disponivel"]
    )

    process_csv(
        "propostas_credito.csv",
        date_columns=["data_entrada_proposta"],
        numeric_columns=[
            "taxa_juros_mensal",
            "valor_proposta",
            "valor_financiamento",
            "valor_entrada",
            "valor_prestacao",
            "quantidade_parcelas",
            "carencia"
        ]
    )

    process_csv(
        "transacoes.csv",
        date_columns=["data_transacao"],
        numeric_columns=["valor_transacao"]
    )

    print("\nCamada Silver concluída.")


if __name__ == "__main__":
    main()
