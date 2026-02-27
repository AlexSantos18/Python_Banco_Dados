import sqlite3
import random

def popular_banco():
    conexao = sqlite3.connect('galeria_arte.db')
    cursor = conexao.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    try:
        # 1. SALÕES (30 registros)
        saloes = [(round(random.uniform(20.0, 150.0), 2), random.randint(1, 4), i) for i in range(1, 31)]
        cursor.executemany("INSERT OR IGNORE INTO SALOES (AREA, ANDAR, NUMERO) VALUES (?, ?, ?)", saloes)

        # 2. AUTORES (30 registros)
        nomes_autores = [
            "Leonardo da Vinci", "Vincent van Gogh", "Pablo Picasso", "Claude Monet", "Salvador Dalí",
            "Frida Kahlo", "Michelangelo", "Rembrandt", "Johannes Vermeer", "Gustav Klimt",
            "Edvard Munch", "Andy Warhol", "Henri Matisse", "Jackson Pollock", "Marc Chagall",
            "Tarsila do Amaral", "Candido Portinari", "Anita Malfatti", "Di Cavalcanti", "Hélio Oiticica",
            "Caravaggio", "Auguste Rodin", "Yayoi Kusama", "Banksy", "Georgia O'Keeffe",
            "Jean-Michel Basquiat", "René Magritte", "Francis Bacon", "Joan Miró", "Ai Weiwei"
        ]
        nacionalidades = ["Italiano", "Holandês", "Espanhol", "Francês", "Espanhol", "Mexicano", "Brasileiro", "Americano", "Japonês", "Britânico"]
        autores = [(i, nomes_autores[i-1], random.choice(nacionalidades)) for i in range(1, 31)]
        cursor.executemany("INSERT OR IGNORE INTO AUTORES (CODIGO, NOME, NACIONALIDADE) VALUES (?, ?, ?)", autores)

        # 3. TURNOS (3 fixos, conforme sua estrutura)
        turnos_data = [('M', 'Manhã'), ('T', 'Tarde'), ('N', 'Noite')]
        cursor.executemany("INSERT OR IGNORE INTO TURNOS (CODTURNO, NOMETURNO) VALUES (?, ?)", turnos_data)

        # 4. OBRAS (30 registros)
        obras = []
        for i in range(1, 31):
            obras.append((i, f"Obra de Arte {i}", random.randint(1500, 2024), random.randint(1, 30), random.randint(1, 30)))
        cursor.executemany("INSERT OR IGNORE INTO OBRAS (CODIGO, TITULO, ANO, SALAO, AUTOR) VALUES (?, ?, ?, ?, ?)", obras)

        # 5. PINTURAS (15 registros - Metade das obras)
        estilos = ["Impressionismo", "Surrealismo", "Cubismo", "Barroco", "Modernismo", "Abstrato"]
        pinturas = [(random.choice(estilos), round(random.uniform(0.5, 5.0), 2), i) for i in range(1, 16)]
        cursor.executemany("INSERT OR IGNORE INTO PINTURAS (ESTILO, AREA, CODIGO) VALUES (?, ?, ?)", pinturas)

        # 6. ESCULTURAS (15 registros - Outra metade das obras)
        materiais = ["Mármore", "Bronze", "Argila", "Aço", "Madeira"]
        esculturas = [(random.choice(materiais), round(random.uniform(10.0, 500.0), 2), round(random.uniform(0.3, 3.0), 2), i) for i in range(16, 31)]
        cursor.executemany("INSERT OR IGNORE INTO ESCULTURAS (MATERIAL, PESO, ALTURA, CODIGO) VALUES (?, ?, ?, ?)", esculturas)

        # 7. FUNCIONÁRIOS (30 registros)
        funcoes = ["Segurança", "Guia", "Curador", "Limpeza", "Recepção"]
        funcionarios = []
        for i in range(1, 31):
            cpf = str(i).zfill(11)
            funcionarios.append((random.choice(['M', 'T', 'N']), random.choice(funcoes), f"Funcionario {i}", round(random.uniform(2000, 8000), 2), cpf))
        cursor.executemany("INSERT OR IGNORE INTO FUNCIONARIOS (TURNO, FUNCAO, NOME, SALARIO, CPF) VALUES (?, ?, ?, ?, ?)", funcionarios)

        # 8. ALOCAÇÕES (30 registros)
        alocacoes = []
        for i in range(1, 31):
            cpf = str(i).zfill(11)
            alocacoes.append(("08:00", "14:00", random.randint(1, 30), cpf))
        cursor.executemany("INSERT OR IGNORE INTO ALOCACOES (HORA_ENTRADA, HORA_SAIDA, NUMERO, CPF) VALUES (?, ?, ?, ?)", alocacoes)

        conexao.commit()
        print("✅ Sucesso: 30 registros inseridos (ou verificados) em cada categoria!")

    except sqlite3.Error as e:
        print(f"❌ Erro ao popular banco: {e}")
    finally:
        conexao.close()

if __name__ == "__main__":
    popular_banco()