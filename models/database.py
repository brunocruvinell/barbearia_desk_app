import sqlite3

class BancoDeDados:
    def __init__(self, nome_banco="barbearia.db"):
        self.conexao = sqlite3.connect(nome_banco)
        self.criar_tabelas()
        self.popular_barbeiros_iniciais()

    def criar_tabelas(self):
        cursor = self.conexao.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                telefone TEXT,
                pontos_fidelidade INTEGER DEFAULT 0
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS barbeiros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                telefone TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agendamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente_nome TEXT,
                barbeiro_nome TEXT,
                servico TEXT,
                valor_final REAL,
                data_hora TEXT,
                status TEXT
            )
        ''')
        self.conexao.commit()

    def popular_barbeiros_iniciais(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT COUNT(*) FROM barbeiros")
        if cursor.fetchone()[0] == 0:
            barbeiros = [("Henrique", "61988888888"), ("Gabriel", "61977777777"), ("Bruno", "61966666666")]
            cursor.executemany("INSERT INTO barbeiros (nome, telefone) VALUES (?, ?)", barbeiros)
            self.conexao.commit()

    def obter_ou_criar_cliente(self, nome: str) -> dict:
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, nome, telefone, pontos_fidelidade FROM clientes WHERE nome LIKE ?", (nome,))
        cliente = cursor.fetchone()
        
        if not cliente:
            cursor.execute("INSERT INTO clientes (nome, telefone, pontos_fidelidade) VALUES (?, ?, ?)", (nome, "000000000", 0))
            self.conexao.commit()
            return {"id": cursor.lastrowid, "nome": nome, "pontos": 0}
        
        return {"id": cliente[0], "nome": cliente[1], "pontos": cliente[3]}

    def atualizar_pontos_cliente(self, cliente_id: int, novos_pontos: int):
        cursor = self.conexao.cursor()
        cursor.execute("UPDATE clientes SET pontos_fidelidade = ? WHERE id = ?", (novos_pontos, cliente_id))
        self.conexao.commit()

    def listar_barbeiros(self) -> list:
        cursor = self.conexao.cursor()
        cursor.execute("SELECT id, nome, telefone FROM barbeiros")
        return cursor.fetchall()

    def listar_clientes(self) -> list:
        cursor = self.conexao.cursor()
        cursor.execute("SELECT nome, pontos_fidelidade FROM clientes")
        return cursor.fetchall()

    def salvar_agendamento(self, cliente_nome, barbeiro_nome, servico, valor, data, status):
        cursor = self.conexao.cursor()
        cursor.execute('''
            INSERT INTO agendamentos (cliente_nome, barbeiro_nome, servico, valor_final, data_hora, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (cliente_nome, barbeiro_nome, servico, valor, data, status))
        self.conexao.commit()