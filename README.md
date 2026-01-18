# Automação de Cadastro de Produtos com Python 🚀

Este projeto é um bot de automação (RPA) desenvolvido em Python para realizar o cadastro automático de produtos em um sistema web. O script simula o uso do mouse e teclado para realizar tarefas repetitivas, como login, navegação e preenchimento de formulários a partir de uma base de dados.

Projeto desenvolvido durante o **Intensivão de Python** da [Hashtag Treinamentos](https://www.hashtagtreinamentos.com/).

## 📋 Funcionalidades

- **Abertura Automática:** Abre o navegador e acessa o sistema da empresa.
- **Login Seguro:** Realiza o login automático na plataforma.
- **Leitura de Dados:** Importa a base de produtos de um arquivo `.csv` utilizando Pandas.
- **Preenchimento em Massa:** Itera sobre cada linha da base de dados e cadastra os produtos no formulário web.
- **Scroll Automático:** Controla a rolagem da página para garantir o fluxo contínuo.

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **PyAutoGUI:** Para automação de controle de mouse e teclado.
* **Pandas:** Para manipulação e leitura da base de dados (CSV).
* **Time:** Para controle de pausas e carregamento de páginas.

## 🏭 Aplicação no Mundo Real (Metrologia & Indústria)

Embora este projeto exemplifique o cadastro de produtos, a lógica de **RPA (Robotic Process Automation)** aplicada aqui tem imenso potencial na indústria e na área de **Metrologia**:

1.  **Relatórios de Calibração:** Automatizar a transferência de dados brutos de medições (Excel) para o software de gestão de certificados.
2.  **Monitoramento:** Preenchimento automático de planilhas de controle de qualidade.
3.  **Eficiência:** Eliminação de erros de digitação (erro humano) e liberação de tempo técnico para análise de dados, em vez de transcrição.

## ⚙️ Como Executar o Projeto

### Pré-requisitos

Certifique-se de ter o Python instalado. Em seguida, instale as bibliotecas necessárias via terminal:

```bash
pip install pyautogui pandas openpyxl

Rodando o Código
Clone este repositório.

Certifique-se de que o arquivo produtos.csv está na mesma pasta do script.

Execute o arquivo Python:

Bash

python codigo.py
⚠️ Atenção: Como o pyautogui controla o mouse e o teclado, não mexa no computador enquanto o script estiver rodando. Para interromper a execução emergencialmente, leve o mouse rapidamente para um dos cantos da tela (fail-safe).

📞 Autor
Kleber Souza

LinkedIn https://www.linkedin.com/in/kleber-souza-023965241/

GitHub https://github.com/KleberSouzzaa

Projeto desenvolvido para fins de aprendizado e portfólio.