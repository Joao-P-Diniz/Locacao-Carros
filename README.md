# 🚗 Sistema de Locação de Carros — Django

Sistema web desenvolvido em **Django** com **Bootstrap**, que simula o funcionamento de uma **locadora de veículos**, permitindo cadastro de usuários, controle de carros, registro de locações, devolução de veículos e dashboards por perfil de acesso.

Projeto desenvolvido com foco **acadêmico e prático**, aplicando conceitos de **CRUD, autenticação, controle de sessão, regras de negócio e modelagem de banco de dados**.

---

## 📌 Funcionalidades

### 🔐 Autenticação e Segurança
- Sistema próprio de login
- Criptografia de senha
- Controle manual de sessão
- Proteção de rotas por perfil

### 👤 Usuários
- Cadastro de usuários
- Perfis de acesso:
  - **Cliente**
  - **Funcionário**
  - **Administrador**

### 🚗 Veículos
- Cadastro de carros
- Listagem de veículos
- Controle de disponibilidade

### 📄 Locações
- Registro de locações
- Cálculo automático do valor da locação
- Devolução de veículos
- Histórico de locações
- Controle de locações ativas e finalizadas

### 📊 Dashboard
- Dashboard dinâmico por perfil
- Cards com indicadores:
  - Total de carros
  - Carros disponíveis
  - Locações ativas
  - Minhas locações (cliente)

### 🎨 Interface
- Layout responsivo com **Bootstrap**
- Navbar global fixa
- Telas de login, cadastro e dashboard organizadas

---

## 🧱 Modelagem do Banco de Dados

O sistema utiliza um **banco de dados relacional**, modelado a partir de um **DER (Diagrama Entidade-Relacionamento)** com as seguintes entidades:

### 🗂️ Entidades
- **Usuário**
- **Carro**
- **Locação**

### 🔗 Relacionamentos
- Um usuário pode realizar várias locações
- Um carro pode ser alugado várias vezes ao longo do tempo
- Uma locação associa um usuário a um carro

O banco segue as **formas normais (3FN)**, garantindo consistência e integridade dos dados.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Django**
- **SQLite**
- **Bootstrap 5**
- **HTML5 / CSS3**
- **Git & GitHub**

---

## 📂 Estrutura do Projeto

```text
Locacao-Carros/
│
├── locadora/          # Configurações centrais do projeto (settings, urls, wsgi).
├── usuarios/          # Gestão de autenticação: login, cadastro e níveis de acesso.
├── carros/            # Catálogo: cadastro, especificações e status dos veículos.
├── locacoes/          # Core do negócio: regras de locação, prazos e devoluções.
├── templates/         # Arquivos HTML globais e componentes de interface.
├── manage.py          # Utilitário de linha de comando do Django.
└── README.md          # Documentação do projeto.
```

---

## ▶️ Como Executar o Projeto

### 1️⃣ Clonar o repositório
```bash
git clone https://github.com/seu-usuario/locadora-carros-django.git
```
### 2️⃣ Criar ambiente virtual
```bash
python -m venv venv
```
### 3️⃣ Ativar o ambiente virtual

**Windows**
```bash
venv\Scripts\activate
```

**Linux/Mac**
```bash
source venv/bin/activate
```
### 4️⃣ Instalar dependências
```bash
pip install django
```
### 5️⃣ Rodar as migrações
```bash
python manage.py migrate
```
### 6️⃣ Executar o servidor
```bash
python manage.py runserver
```


Acesse no navegador:
```bash
http://127.0.0.1:8000/
```

## DER (Diagrama Entidade–Relacionamento): SISTEMA DE LOCAÇÃO DE CARROS

O sistema é baseado em um **banco de dados relacional**, com entidades bem definidas, normalizadas e relacionamentos claros entre **Usuários**, **Carros** e **Locações**.

<img width="564" height="743" alt="DER - Locação de Carros drawio" src="https://github.com/user-attachments/assets/ebc0c931-ddaf-40c3-88a6-dbda0f2a814d" />

## 🎓 Objetivo Acadêmico

Este projeto foi desenvolvido como trabalho prático, aplicando conceitos de:

- Análise e Projeto de Sistemas
- Modelagem de dados (DER)
- Desenvolvimento Web com Django
- CRUD completo
- Regras de negócio
- Segurança e autenticação

## 👨‍💻 Autor

**João Pedro Diniz**

Projeto desenvolvido para fins acadêmicos e de aprendizado.
