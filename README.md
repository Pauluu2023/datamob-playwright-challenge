# Suíte de Testes Automatizados - Playwright com Python

Este repositório contém a solução do desafio técnico de automação de testes para a **DataMob**.

A suíte realiza a validação de cenários críticos e negativos na aplicação web pública [SauceDemo](https://www.saucedemo.com/).

## Tecnologias Utilizadas

* **Linguagem:** Python 3.10+
* **Framework de Automação:** Playwright
* **Runner de Testes:** Pytest
* **Relatório de Execução:** Pytest-HTML
* **Design Pattern:** Page Object Model (POM)

## Estrutura do Projeto
├── config/             # Configurações de ambiente e constantes
├── pages/              # Mapeamento de elementos e ações (Page Object Model)
├── tests/              # Cenários de testes automatizados e fixtures
├── pytest.ini          # Configurações de execução e relatórios do Pytest
└── requirements.txt    # Dependências do projeto


## Instruções de Instalação e Execução

### 1. Pré-requisitos
* Python 3.10 ou superior instalado.
* Git instalado.

### 2. Instalação de Dependências
Clone o repositório e instale as dependências:

```bash
# Instalar bibliotecas Python necessárias
pip install -r requirements.txt

# Instalar os navegadores do Playwright
playwright install