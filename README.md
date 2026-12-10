# Plataforma Web de Integração e Automação de Processos

**Curso:** Sistemas para Internet  
**Estado:** Protótipo beta / projeto acadêmico demonstrativo

## Sobre o projeto

Aplicação web inicial para cadastrar processos simples e acompanhar seu andamento em três etapas: **Pendente**, **Em andamento** e **Concluído**.

Nesta versão, o usuário pode cadastrar título, descrição e responsável, visualizar os processos e atualizar manualmente a etapa de cada registro. A proposta serve como ponto de partida para estudar formulários, rotas web, persistência de dados e operações básicas de um fluxo de trabalho.

## Tecnologias

- Python 3.10 ou superior;
- Flask;
- HTML e CSS;
- MySQL;
- mysql-connector-python.

## Preparação do banco

1. Inicie o serviço MySQL.
2. Execute o arquivo `schema.sql` em um cliente MySQL.
3. Copie `.env.example` para `.env` e ajuste as configurações de banco.
4. Exporte as variáveis do arquivo `.env` no terminal ou configure-as na sua IDE. O protótipo não carrega o arquivo `.env` automaticamente.

## Como executar

```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```

Acesse `http://127.0.0.1:5000` no navegador.

## Escopo da versão beta

- cadastro de processos;
- listagem dos processos cadastrados;
- atualização manual da etapa de cada processo;
- armazenamento em MySQL.

## Limitações

- Não possui login ou perfis de usuário.
- Não integra serviços externos nesta versão.
- Não possui notificações nem execução automática em segundo plano.
- Utiliza o servidor de desenvolvimento do Flask; não é adequado para produção.

## Observação sobre a origem

Este repositório contém uma reconstrução demonstrativa de um possível projeto integrador acadêmico. O código foi preparado agora para representar um protótipo de escopo inicial; não é um registro histórico de código produzido durante o período letivo.
