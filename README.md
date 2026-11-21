# Banco Vitória/26

Projeto de Engenharia de Dados desenvolvido para uma plataforma de dados bancários, contemplando ingestão, armazenamento, processamento, orquestração e disponibilização de dados para análises.

## Objetivo

Construir um pipeline de Engenharia de Dados utilizando dados bancários reais do conjunto de dados Banvic.

## Tecnologias

- Git e GitHub
- Python
- Meltano
- PostgreSQL
- Apache Airflow
- Docker
- Kubernetes
- PySpark
- Terraform

## Arquitetura de Dados

O projeto seguirá a arquitetura Medallion:

- **Bronze:** dados brutos.
- **Silver:** dados limpos e tratados.
- **Gold:** dados preparados para análises.

## Fonte de Dados

Conjunto de dados bancários Banvic, composto por arquivos CSV.

## Infraestrutura

A infraestrutura inicial utiliza Docker Compose para execução dos serviços.

- PostgreSQL 16 em container Docker.
- Configuração de variáveis de ambiente.
- Persistência de dados utilizando volumes Docker.
- Estrutura preparada para integração com os próximos componentes do pipeline.

## Desenvolvimento

Projeto desenvolvido com foco em aprendizado prático (Hands-on), documentação técnica, versionamento e boas práticas de Engenharia de Dados.

Cada etapa é implementada, executada e validada antes do avanço para a próxima fase.
