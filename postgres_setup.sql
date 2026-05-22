-- Script SQL para criar o banco de dados e a tabela inicial no PostgreSQL.
-- Use este arquivo apenas se você estiver conectado ao PostgreSQL como um usuário com permissão para criar banco.

-- 1) Cria o banco de dados (substitua financas_db pelo nome que quiser)
CREATE DATABASE financas_db;

-- 2) Conecta no banco criado (use um cliente psql ou execute separadamente)
-- No psql, execute:  

-- 3) A tabela será criada automaticamente pelo SQLAlchemy quando você rodar app.py,
-- então você não precisa criar a tabela manualmente aqui.
-- Se quiser criar manualmente, use este comando abaixo:

-- CREATE TABLE usuario (
--     id SERIAL PRIMARY KEY,
--     nome VARCHAR(120) NOT NULL,
--     email VARCHAR(120) UNIQUE NOT NULL,
--     senha_hash VARCHAR(128) NOT NULL
-- );
