# 🥬 Sistema de Cadastro Hortifrúti — Streamlit & MySQL

Aplicação web desenvolvida em **Python** com **Streamlit** integrada a um banco de dados **MySQL** para cadastro e gerenciamento de produtos de um hortifrúti.

## 🚀 Funcionalidades

* **📦 Cadastro de Produtos:** Interface simples para registrar novos itens no banco de dados informando nome, tipo/categoria e preço.
* **🗄️ Persistência em MySQL:** Conexão direta com banco de dados relacional utilizando usuário dedicado com permissões específicas.

## 🛠️ Tecnologias Utilizadas

* **Python 3.12**
* **Streamlit** (Interface web interativa)
* **MySQL** (Banco de dados relacional)
* **MySQL Connector Python** (Driver de conexão entre Python e MySQL)
* **Pandas** (Manipulação de dados)

## 📁 Estrutura do Projeto

```text
MYSQL_PROJETO/
├── app.py          # Interface web desenvolvida em Streamlit
├── banco.py        # Módulo de conexão e inserção de dados no MySQL
├── .gitignore      # Arquivos e pastas ignorados pelo Git
└── README.md       # Documentação do projeto
```

## ⚙️ Como Rodar o Projeto Localmente

### 1. Pré-requisitos
Certifique-se de ter instalados na sua máquina:
* [Python 3.10+](https://python.org)
* [MySQL Server & Workbench](https://mysql.com)

### 2. Configurar o Banco de Dados
Abra o **MySQL Workbench** conectado ao seu servidor local (`root`) e execute o script abaixo para criar o banco, a tabela e o usuário da aplicação:

```sql
CREATE DATABASE hortfrut;
USE hortfrut;

CREATE TABLE produto (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(60) NOT NULL,
    tipo VARCHAR(30) NOT NULL,
    preco DECIMAL(7,2) NOT NULL
);

CREATE USER 'app_hotfrut'@'localhost' IDENTIFIED BY 'App@Horti2026';
GRANT SELECT, INSERT, UPDATE ON hortfrut.* TO 'app_hotfrut'@'localhost';
FLUSH PRIVILEGES;
```

*(Nota: Caso a segunda coluna da sua tabela no banco tenha outro nome, como `categoria`, ajuste a query na função `cadastrar` dentro de `banco.py` conforme a estrutura criada).*

### 3. Clonar o Repositório e Instalar as Dependências
No terminal, execute:

```bash
git clone https://github.com
cd Projeto-streamlit-mysql
pip install streamlit mysql-connector-python pandas
```

### 4. Executar a Aplicação
Inicie o servidor do Streamlit:

```bash
python -m streamlit run app.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`.

---

Desenvolvido por **Paulo Silva** ([pauloxzv322-rgb](https://github.com/pauloxzv322-rgb)).
