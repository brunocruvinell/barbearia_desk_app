# ✂️ Sistema de Gestão de Barbearia - Desk App III (MVC + Banco de Dados)

Repositório destinado ao projeto prático de Programação Orientada a Objetos (Engenharia de Software - UnB). O objetivo deste sistema é aplicar os conceitos arquiteturais e pilares da orientação a objetos no desenvolvimento de uma aplicação Desktop utilizando Python, interface gráfica (Tkinter) e persistência de dados.

## 🎥 Apresentação do Projeto

[**Clique aqui para assistir ao vídeo de apresentação e demonstração do sistema no YouTube**](https://youtu.be/vLQ6MQ0niQg)

## 🆕 O que mudou na Versão III?

Esta versão traz duas atualizações estruturais massivas:
1. **Banco de Dados Relacional:** O sistema deixou de usar armazenamento em memória (volátil) e passou a persistir clientes, barbeiros e agendamentos utilizando **SQLite**.
2. **Arquitetura MVC Modular:** O código foi refatorado e dividido em diretórios (`models`, `views`, `controllers`), isolando completamente a lógica de negócio e o acesso aos dados da interface gráfica, facilitando a manutenção e escalabilidade.

## 🏗️ Modelagem do Sistema (Diagrama UML)

O diagrama abaixo ilustra a estrutura de classes, atributos, métodos, relações entre as entidades e a camada de persistência.

```mermaid
classDiagram
    class Barbearia {
        -String nome
        +registrarAgendamento(Agendamento)
    }

    class DatabaseManager {
        <<Singleton>>
        -Connection conexao
        +conectar()
        +desconectar()
        +executarQuery(String query)
    }

    class DAO {
        <<interface>>
        +salvar(Object)
        +buscarTodos() List
        +deletar(int id)
    }

    class Pessoa {
        <<abstract>>
        #String nome
        #String telefone
    }

    class Cliente {
        -int pontosFidelidade
    }

    class Barbeiro {
    }

    class Servico {
        <<abstract>>
        #String descricao
        #float valorBase
        +calcularPreco()* float
    }

    class CorteCabelo {
        -boolean usaNavalha
        +calcularPreco() float
    }

    class TratamentoBarba {
        -boolean toalhaQuente
        +calcularPreco() float
    }

    class StatusAgendamento {
        <<enumeration>>
        PENDENTE
        CONCLUIDO
        CANCELADO
    }

    class FormaPagamento {
        <<interface>>
        +processarPagamento(valor float) float
    }

    class Agendamento {
        -Cliente cliente
        -Barbeiro barbeiro
        -Servico servico
        -String dataHora
        -StatusAgendamento status
        -FormaPagamento metodoPagamento
        +finalizarAtendimento(pagamento FormaPagamento, gerador GeradorRecibo)
    }

    %% Relações de Herança
    Pessoa <|-- Cliente : Herança
    Pessoa <|-- Barbeiro : Herança
    Servico <|-- CorteCabelo : Herança
    Servico <|-- TratamentoBarba : Herança

    %% Padrões e Interfaces
    DAO <|.. DatabaseManager : Implementa Persistência
    Barbearia ..> DAO : Utiliza

    %% Relações Estruturais e Associações
    Barbearia *-- Agendamento : Composição
    Agendamento -- Cliente : Associação
    Agendamento -- Barbeiro : Associação
    Agendamento -- Servico : Associação
    Agendamento -- StatusAgendamento : Associação
    Agendamento -- FormaPagamento : Associação