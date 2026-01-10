# 🚗 Sistema de Locação de Carros — Django

Sistema web desenvolvido em **Python** e **Django** com **Bootstrap**, que simula o funcionamento de uma **locadora de veículos**, permitindo cadastro de usuários, controle de carros, registro de locações, devolução de veículos e dashboards por perfil de acesso. 

Projeto desenvolvido com foco **acadêmico e prático** para a matéria de Desenvolvimento Web 2, aplicando conceitos de **CRUD, autenticação, controle de sessão, regras de negócio e modelagem de banco de dados**.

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
## Galeria do Projeto
### Tela Login e Tela de Cadastro

<table>
  <tr>
    <td><img width="500"  alt="Captura de tela 2026-01-10 084433" src="https://github.com/user-attachments/assets/3fc4d41d-7051-46bc-9351-1ff0d98a44ec" /></td>
    <td><img width="500" alt="Captura de tela 2026-01-10 084512" src="https://github.com/user-attachments/assets/104c57db-f500-4927-abef-db0038c66948" /></td>
  </tr>
</table>

### Tela do Cliente
<table>
  <tr>
    <td><img width="500" alt="Captura de tela 2026-01-10 084614" src="https://github.com/user-attachments/assets/6b3a43ec-5f5f-456d-adf5-3243aa4054f4" /></td>
    <td><img width="500" alt="Captura de tela 2026-01-10 084645" src="https://github.com/user-attachments/assets/9f17d5ec-7cbc-4c61-824d-37601cf36dc3" /></td>
    <td><img width="500" alt="Captura de tela 2026-01-10 084715" src="https://github.com/user-attachments/assets/4138abf2-91b0-4985-92e0-7659eb67ead8" /></td>
  </tr>
</table>

### Telas do Funcionario
<table>
  <tr>
    <td><img width="500" alt="Captura de tela 2026-01-10 084804" src="https://github.com/user-attachments/assets/101bc680-c5db-4911-9f4e-c7f5a95e601a" /></td>
    <td><img width="500" alt="Captura de tela 2026-01-10 084857" src="https://github.com/user-attachments/assets/47b9ac30-7372-42fa-bb43-747630fa959d" /></td>
    <td><img width="500" alt="Captura de tela 2026-01-10 084834" src="https://github.com/user-attachments/assets/7d0f05a5-21f7-463a-9491-d159dc64ddd7" /></td>
  </tr>
</table>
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
