# README - Pipeline de Unificação de Dados

## Visão Geral

Este projeto contém um pipeline simples para consolidação de dados provenientes de duas empresas distintas (**Empresa A** e **Empresa B**) em uma única base padronizada.

As fontes de dados possuem formatos diferentes (**JSON** e **CSV**) e nomenclaturas de colunas distintas. O pipeline realiza a leitura dos arquivos, aplica regras de padronização e gera um único arquivo CSV consolidado para consumo posterior.

## Funcionalidades

* Leitura de arquivos JSON e CSV.
* Padronização de nomes de colunas entre diferentes fontes.
* Tratamento e normalização de dados.
* Mapeamento de campos equivalentes.
* Consolidação dos registros em uma única estrutura.
* Exportação do resultado final em formato CSV.

---

## Estrutura do Projeto

```text
.
├── data_raw/
│   ├── empresa_a.json
│   └── empresa_b.csv
│
├── data_processed/
│   └── dados_unificados.csv
│
├── notebooks/
│   └── exploracao_dados.ipynb
│
├── scripts/
│   ├── fusao_mercado_fev.py
│   └── processamento_dados.py
│
└── README.md
```

---

## Fluxo do Pipeline

### 1. Extração

Os dados são carregados a partir dos arquivos disponíveis na pasta `data_raw`.

**Fontes:**

* Empresa A → JSON
* Empresa B → CSV

---

### 2. Transformação

Nesta etapa os dados passam por um processo de padronização para garantir compatibilidade entre as diferentes fontes.

#### Padronização de Colunas

Exemplo de mapeamento:

| Empresa A    | Empresa B     | Padrão   |
| ------------ | ------------- | -------- |
| nome_cliente | customer_name | nome     |
| email        | email_address | email    |
| telefone     | phone         | telefone |

#### Tratamentos Aplicados

* Renomeação de colunas para um padrão único.
* Remoção de espaços em branco desnecessários.
* Normalização de textos.
* Tratamento de valores ausentes.
* Ajuste de formatos de dados quando necessário.
* Seleção apenas dos campos relevantes para a consolidação.

---

### 3. Consolidação

Após a transformação, os registros das duas fontes são unificados em uma única estrutura de dados.

```text
Empresa A (JSON)
        +
Empresa B (CSV)
        ↓
Base Consolidada
```

---

### 4. Exportação

O resultado final é salvo na pasta `data_processed`.

```text
data_processed/dados_unificados.csv
```

---

## Como Executar

Execute o script principal do pipeline:

```bash
python scripts/main.py
```

---

## Exemplo de Saída

```csv
nome,email,telefone
João Silva,joao@email.com,11999999999
Maria Souza,maria@email.com,11888888888
Pedro Lima,pedro@email.com,11777777777
```

---

## Tecnologias Utilizadas

* Python 3.x
* Biblioteca padrão `json`
* Biblioteca padrão `csv`
* Jupyter Notebook (análise e validação dos dados)

---

## Objetivo

Disponibilizar uma base única e padronizada a partir de fontes heterogêneas, simplificando processos de análise, integração e geração de relatórios. O pipeline foi desenvolvido com foco em simplicidade, rastreabilidade e fácil manutenção.
