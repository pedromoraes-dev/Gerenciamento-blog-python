# Sistema de Blog com Python + SQLAlchemy + PostgreSQL

## Visão Geral
Este projeto implementa um sistema de blog simples utilizando Python e SQLAlchemy, com foco na modelagem relacional e manipulação de dados via ORM.

A aplicação permite:
- Cadastro de usuários
- Criação de posts vinculados a usuários
- Consulta de usuários com seus respectivos posts

---

## Objetivo
Demonstrar na prática:
- Modelagem de entidades relacionais (1:N)
- Uso de ORM para abstração do banco de dados
- Gerenciamento de sessões e persistência
- Estrutura base de um backend orientado a dados

---

## Stack
- Python
- SQLAlchemy
- PostgreSQL

---

## Arquitetura

O projeto é dividido em 4 partes principais:

### 1. Conexão com banco
Responsável por:
- Criar engine de conexão
- Gerenciar sessões
- Definir base declarativa

### 2. Modelos (ORM)
- `User` → entidade principal
- `Post` → entidade relacionada

Relacionamento:
- 1 usuário → N posts

---

### 3. Camada de aplicação
Funções responsáveis por:
- Inserção de usuários
- Inserção de posts
- Consulta de dados

---

### 4. Interface CLI
Menu interativo no terminal para execução das operações.