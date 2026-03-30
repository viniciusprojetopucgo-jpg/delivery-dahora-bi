# 📊 Delivery Dahora - Business Intelligence & Data Infrastructure

![Dashboard](img/dashboard.png)

## 🎯 Objetivo do Projeto
Este projeto foi desenvolvido para resolver a falta de clareza nos dados de faturamento de um delivery. O foco foi criar uma infraestrutura robusta que centraliza as vendas e permite o acompanhamento trimestral (Jan, Fev, Mar) de clientes, produtos e regiões mais lucrativas.

---

## 🛠️ Tecnologias Utilizadas

* **Infraestrutura:** Docker (Containerização do ambiente).
* **Banco de Dados:** PostgreSQL (Hospedado na nuvem via Railway).
* **Gestão de Dados:** DBeaver (Consultas SQL e manutenção).
* **BI & Data Viz:** Power BI Desktop (Dashboard Interativo).

---

## 🏗️ Arquitetura da Solução

1.  **Backend & Cloud:** Subida de um container Docker com PostgreSQL no Railway para garantir disponibilidade 24/7.
2.  **Modelagem:** Estruturação de tabelas para registrar `cliente`, `bairro`, `produto`, `valor` e `data_venda`.
3.  **Processamento:** Consultas SQL para validação de integridade e limpeza de dados.
4.  **Frontend (BI):** Conexão direta via Gateway para o Power BI, transformando linhas de banco de dados em insights visuais.

---

## 📈 Insights Gerados pelo Dashboard

* **Análise de Churn:** Identificação de clientes que compraram em Janeiro mas não retornaram em Março.
* **Faturamento por Região:** Mapeamento dos bairros com maior ticket médio para direcionamento de marketing.
* **Evolução Trimestral:** Acompanhamento da saúde financeira mês a mês, permitindo prever demandas de estoque.

---

## 🚀 Como Executar o Projeto

1. Certifique-se de ter o **Docker** instalado.
2. Clone este repositório.
3. Utilize o arquivo `.pbix` no Power BI para visualizar o dashboard interativo.

---

## 🧑‍💻 Autor
**Vinícius Panisio**
* IT Coordinator | Estudante de TI (PUC-GO)
* Foco: Backend, Automação e Infraestrutura em Nuvem.