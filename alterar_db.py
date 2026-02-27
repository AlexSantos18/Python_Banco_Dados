import sqlite3

# Conecta ao banco de dados
conexao = sqlite3.connect('galeria_arte.db')
cursor = conexao.cursor()

# IMPORTANTE: Habilita a verificação de chaves estrangeiras no SQLite
cursor.execute("PRAGMA foreign_keys = ON;")

sql_completo = """
-- 1. Tabelas Independentes (sem chaves estrangeiras)
CREATE TABLE IF NOT EXISTS AUTORES (
    CODIGO INTEGER PRIMARY KEY,
    NOME VARCHAR(50),
    NACIONALIDADE VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS SALOES (
    AREA NUMERIC(5,2),
    ANDAR INTEGER,
    NUMERO INTEGER PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS TURNOS (
    CODTURNO CHAR(1) PRIMARY KEY,
    NOMETURNO VARCHAR(5)
);

-- 2. Tabela OBRAS (referencia Autores e Salões)
CREATE TABLE IF NOT EXISTS OBRAS (
    CODIGO INTEGER PRIMARY KEY,
    TITULO VARCHAR(50),
    ANO INTEGER,
    SALAO INTEGER,
    AUTOR INTEGER,
    FOREIGN KEY (SALAO) REFERENCES SALOES (NUMERO),
    FOREIGN KEY (AUTOR) REFERENCES AUTORES (CODIGO)
);

-- 3. Especializações de OBRAS (Pinturas e Esculturas)
CREATE TABLE IF NOT EXISTS PINTURAS (
    ESTILO VARCHAR(30),
    AREA NUMERIC(5,2),
    CODIGO INTEGER PRIMARY KEY,
    FOREIGN KEY (CODIGO) REFERENCES OBRAS (CODIGO)
);

CREATE TABLE IF NOT EXISTS ESCULTURAS (
    MATERIAL VARCHAR(30),
    PESO NUMERIC(6,2),
    ALTURA NUMERIC(5,2),
    CODIGO INTEGER PRIMARY KEY,
    FOREIGN KEY (CODIGO) REFERENCES OBRAS (CODIGO)
);

-- 4. Tabelas de Funcionários e Alocações
CREATE TABLE IF NOT EXISTS FUNCIONARIOS (
    TURNO CHAR(1),
    FUNCAO VARCHAR(20),
    NOME VARCHAR(50),
    SALARIO NUMERIC(7,2),
    CPF CHAR(11) PRIMARY KEY,
    FOREIGN KEY (TURNO) REFERENCES TURNOS (CODTURNO)
);

CREATE TABLE IF NOT EXISTS ALOCACOES (
    HORA_ENTRADA CHAR(5),
    HORA_SAIDA CHAR(5),
    NUMERO INTEGER,
    CPF CHAR(11),
    PRIMARY KEY(NUMERO, CPF),
    FOREIGN KEY (NUMERO) REFERENCES SALOES (NUMERO),
    FOREIGN KEY (CPF) REFERENCES FUNCIONARIOS (CPF)
);
"""

try:
    # Executa todo o bloco SQL
    cursor.executescript(sql_completo)
    print("Sucesso: Todas as tabelas (incluindo PINTURAS) foram criadas com as relações!")
    conexao.commit()
    
except sqlite3.Error as e:
    print(f"Erro ao processar o banco de dados: {e}")

finally:
    conexao.close()