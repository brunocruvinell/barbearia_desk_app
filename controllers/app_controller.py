from datetime import datetime
from models.negocio import (
    StatusAgendamento, PagamentoPix, PagamentoCartao, 
    CorteCabelo, TratamentoBarba
)

class AppController:
    """
    O Controller é a ponte entre a Interface Gráfica (View) e o Banco/Regras de Negócio (Model).
    Nenhuma regra do Tkinter deve entrar aqui.
    """
    def __init__(self, db):
        self.db = db

    def listar_clientes(self):
        return self.db.listar_clientes()

    def listar_barbeiros(self):
        return self.db.listar_barbeiros()

    def processar_agendamento(self, nome_cliente, idx_barbeiro, tipo_servico, tipo_pagamento):
        barbeiros_db = self.listar_barbeiros()
        
        if idx_barbeiro < 0 or idx_barbeiro >= len(barbeiros_db):
            raise ValueError("Barbeiro selecionado é inválido.")
            
        nome_barbeiro = barbeiros_db[idx_barbeiro][1]
        
        # Instancia as regras de negócio com base nas opções selecionadas na View
        servico = CorteCabelo(usa_navalha=True) if tipo_servico == "corte" else TratamentoBarba(toalha_quente=True)
        pagamento = PagamentoPix() if tipo_pagamento == "pix" else PagamentoCartao()
        
        # Calcula valores
        valor_original = servico.calcular_preco()
        valor_final = pagamento.processar_pagamento(valor_original)
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        
        # Interage com o Banco de Dados (Model)
        dados_cliente = self.db.obter_ou_criar_cliente(nome_cliente)
        novos_pontos = dados_cliente["pontos"] + 10
        
        self.db.atualizar_pontos_cliente(dados_cliente["id"], novos_pontos)
        self.db.salvar_agendamento(
            dados_cliente["nome"], nome_barbeiro, servico.descricao, 
            valor_final, data_hora, StatusAgendamento.CONCLUIDO.value
        )
        
        # Prepara e retorna o recibo para a View exibir
        recibo = (
            f"--- RECIBO DE ATENDIMENTO ---\n"
            f"Data: {data_hora} | Status: {StatusAgendamento.CONCLUIDO.value}\n"
            f"Cliente: {dados_cliente['nome']} (Novo Saldo de Pontos: {novos_pontos})\n"
            f"Profissional: {nome_barbeiro}\n"
            f"Serviço: {servico.descricao}\n"
            f"VALOR FINAL PAGO: R$ {valor_final:.2f}\n"
            f"-----------------------------"
        )
        
        return recibo