from abc import ABC, abstractmethod
from enum import Enum

class StatusAgendamento(Enum):
    PENDENTE = "Pendente"
    CONCLUIDO = "Concluído"

class FormaPagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor: float) -> float: 
        pass

class PagamentoPix(FormaPagamento):
    def processar_pagamento(self, valor: float) -> float: 
        return valor * 0.95

class PagamentoCartao(FormaPagamento):
    def processar_pagamento(self, valor: float) -> float: 
        return valor

class Servico(ABC):
    def __init__(self, descricao: str, valor_base: float):
        self.descricao = descricao
        self.valor_base = valor_base
        
    @abstractmethod
    def calcular_preco(self) -> float: 
        pass

class CorteCabelo(Servico):
    def __init__(self, usa_navalha: bool):
        super().__init__("Corte de Cabelo", 40.0)
        self.usa_navalha = usa_navalha
        
    def calcular_preco(self) -> float:
        return self.valor_base + (10.0 if self.usa_navalha else 0.0)

class TratamentoBarba(Servico):
    def __init__(self, toalha_quente: bool):
        super().__init__("Tratamento de Barba", 30.0)
        self.toalha_quente = toalha_quente
        
    def calcular_preco(self) -> float:
        return self.valor_base + (15.0 if self.toalha_quente else 0.0)