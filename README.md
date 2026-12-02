
# Banco Vitória/26 — Projeto de Engenharia de Dados

Projeto de portfólio desenvolvido para simular uma plataforma de dados bancários, contemplando ingestão, armazenamento, transformação, orquestração e disponibilização de dados para análises.

## Objetivo

Construir um pipeline de Engenharia de Dados utilizando o conjunto de dados bancários Banvic, aplicando conceitos de arquitetura Medallion, automação, infraestrutura como código e boas práticas de desenvolvimento.

## Tecnologias

- **Linguagem e processamento:** Python, Pandas
- **Ingestão:** Meltano
- **Banco de dados:** PostgreSQL 16
- **Orquestração:** Apache Airflow 3.1.3
- **Containerização:** Docker e Docker Compose
- **Infraestrutura como código:** Terraform
- **Orquestração de containers:** Kubernetes (experimentação)
- **Versionamento:** Git e GitHub

## Arquitetura

O projeto utiliza o padrão Medallion, organizado em três camadas:

| Camada | Descrição |
|---|---|
| Bronze (RAW) | Dados originais recebidos em arquivos CSV |
| Silver | Dados tratados, padronizados e preparados para consumo |
| Gold | Modelagem dimensional com tabelas de dimensões e fatos |

### Fluxo de dados

```mermaid
flowchart TD
    A[Dataset Banvic - CSV] --> B[Meltano]
    B --> C[Bronze / RAW]
    C --> D[Silver - Python / Pandas]
    D --> E[Gold - Modelagem Dimensional]
    E --> F[PostgreSQL]
    G[Apache Airflow] --> C
    G --> D
    G --> E
    G --> F
```

## Pipeline de dados

A execução é automatizada pelo Apache Airflow por meio da DAG `banco_vitoria_pipeline`.

As tarefas executadas são:

1. `check_raw_files`: verifica a disponibilidade dos arquivos de origem.
2. `transform_silver`: executa a transformação e preparação dos dados.
3. `transform_gold`: gera as dimensões e tabelas fato.
4. `load_postgres`: carrega os dados da camada Gold no PostgreSQL.

## Modelagem Gold

A camada Gold disponibiliza seis tabelas:

| Tabela | Registros |
|---|---:|
| dim_agencias | 10 |
| dim_clientes | 998 |
| dim_colaboradores | 100 |
| dim_contas | 999 |
| fato_propostas_credito | 2.000 |
| fato_transacoes | 71.999 |

Total: **76.106 registros** na camada Gold.

## Infraestrutura

A execução principal utiliza Docker Compose, com serviços de Airflow e PostgreSQL.

A infraestrutura contempla:

- PostgreSQL 16 em container Docker.
- Apache Airflow para orquestração.
- Configuração por variáveis de ambiente.
- Persistência de dados.
- Terraform para infraestrutura como código.
- Experimentação com Kubernetes durante o desenvolvimento.

O Kubernetes foi explorado durante o projeto, mas não é utilizado na execução final da pipeline, que utiliza Docker Compose.

## Organização do projeto

```text
banco-vitoria-26/
├── dags/
├── data/
│   ├── raw/
│   ├── silver/
│   └── gold/
├── docker/
├── docs/
├── meltano/
├── scripts/
├── terraform
├── requirements.txt
└── README.md
```

## Execução e validação

O pipeline foi executado e validado no ambiente Docker, com as quatro tarefas da DAG concluídas com sucesso.

A carga da camada Gold no PostgreSQL foi validada, confirmando a persistência das seis tabelas e seus respectivos registros.

## Segurança e configuração

As credenciais e configurações sensíveis são armazenadas em arquivos de ambiente locais, não versionados no GitHub.

O arquivo `docker/.env` é utilizado para configurar as variáveis necessárias à execução dos serviços.

## Resultados e competências demonstradas

O projeto demonstra conhecimentos práticos em:

- Ingestão e integração de dados.
- Processamento e transformação com Python e Pandas.
- Arquitetura Medallion.
- Modelagem dimensional.
- SQL e PostgreSQL.
- Orquestração de pipelines com Apache Airflow.
- Containerização com Docker.
- Infraestrutura como código com Terraform.
- Versionamento e documentação com Git e GitHub.

## Repositório

[GitHub — Banco Vitória/26](https://github.com/JulioPeniche/banco-vitoria-26)
