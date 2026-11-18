# Dia 05 — Validação e qualidade dos dados

## 1. Contexto

Projeto: Banco Vitória/26
Camada analisada: RAW
Banco: PostgreSQL
Total de registros: 76.206
Tabelas analisadas: 7

## 2. Validação das chaves primárias

Resultado: APROVADO

| Tabela | Registros | Chaves distintas |
|---|---:|---:|
| agencias | 10 | 10 |
| clientes | 998 | 998 |
| colaboradores | 100 | 100 |
| colaborador_agencia | 100 | 100 |
| contas | 999 | 999 |
| propostas_credito | 2.000 | 2.000 |
| transacoes | 71.999 | 71.999 |

Nenhuma chave nula ou duplicada foi identificada.

## 3. Integridade referencial

Foram identificados 5 registros órfãos:

- 1 conta associada ao cliente 528.
- 4 propostas de crédito associadas ao cliente 528.

O cliente 528 não existe em clientes.csv.

Conclusão: inconsistência já presente nos dados de origem.
Os registros foram preservados na camada RAW.

Os demais relacionamentos verificados não apresentaram registros órfãos.

## 4. Valores nulos

Os campos selecionados para análise nas sete tabelas não apresentaram valores nulos.

Observação: a verificação contemplou os campos definidos nos testes, não todas as colunas das tabelas.

## 5. Validação financeira

### Contas
- Saldo total negativo: 0.
- Saldo disponível negativo: 0.
- Saldo disponível maior que saldo total: 248.

As 248 ocorrências precisam de confirmação da regra de negócio.

### Transações
- Valores negativos: 59.748.
- Valores iguais a zero: 0.

Os valores negativos são compatíveis com saídas financeiras, como Pix Saque e Compra Crédito. Classificação sujeita à confirmação da semântica dos dados.

### Propostas de crédito
- Valores financeiros negativos: 0.
- Taxas de juros negativas ou iguais a zero: 0.
- Quantidade de parcelas inválida: 0.
- Carência negativa: 0.
- Propostas que respeitam a relação financiamento - entrada = valor da proposta: 2.000 de 2.000.

A relação financeira foi confirmada em todas as propostas.

## 6. Validação de datas

Oito campos de datas foram analisados.

Total de ocorrências verificadas: 78.103.

- Datas vazias: 0.
- Datas inválidas: 0.
- Datas futuras: 0.
- Datas anteriores a 1900: 0.

Resultado: aprovado nos campos analisados.

## 7. Pendências identificadas

1. Investigar a referência ao cliente 528 ausente na origem.
2. Confirmar a regra de negócio dos 248 casos de saldo disponível maior que saldo total.
3. Confirmar formalmente a interpretação dos valores negativos das transações.

## 8. Decisão técnica

Nenhum dado foi excluído ou alterado.

A camada RAW permanece preservada, inclusive com as inconsistências encontradas na origem.

As regras de tratamento serão consideradas nas próximas etapas de transformação.

## 9. Status do Dia 05

Validações executadas e resultados documentados.

Status: CONCLUÍDO COM PENDÊNCIAS DE QUALIDADE IDENTIFICADAS.
