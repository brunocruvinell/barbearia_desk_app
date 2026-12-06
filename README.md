# ✂️ Sistema de Gestão de Barbearia: Desk App III (MVC + Banco de Dados)

Repositório destinado ao projeto prático de Programação Orientada a Objetos (Engenharia de Software - UnB). O objetivo deste sistema é aplicar os conceitos arquiteturais e pilares da orientação a objetos no desenvolvimento de uma aplicação Desktop utilizando Python, interface gráfica (Tkinter) e persistência de dados.


## 🆕 O que mudou na Versão III?

Esta versão traz duas mudanças estruturais:
1. **Banco de Dados Relacional:** O sistema deixou de usar armazenamento em memória (volátil) e passou a persistir clientes, barbeiros e agendamentos utilizando **SQLite**.
2. **Arquitetura MVC Modular:** O código foi refatorado e dividido em diretórios (`models`, `views`, `controllers`), isolando completamente a lógica de negócio e o acesso aos dados da interface gráfica, o que facilita a manutenção e a evolução do código.

## 🏗️ Modelagem do Sistema (Diagrama UML)

O diagrama abaixo mostra a modelagem completa feita para a disciplina: classes, atributos, métodos, relações entre as entidades e a camada de persistência.

> **Situação atual do código:** as classes de domínio implementadas são `Servico` (com `CorteCabelo` e `TratamentoBarba`), `FormaPagamento` (com `PagamentoPix` e `PagamentoCartao`) e o enum `StatusAgendamento`. Clientes, barbeiros e agendamentos são guardados direto em tabelas do SQLite pela classe `BancoDeDados`.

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
```
## 🧠 Orientação a Objetos no código

- **Abstração:** `Servico` e `FormaPagamento` são classes abstratas (`ABC`) com métodos abstratos.
- **Herança:** `CorteCabelo` e `TratamentoBarba` herdam de `Servico`; `PagamentoPix` e `PagamentoCartao` herdam de `FormaPagamento`.
- **Polimorfismo:** cada serviço sobrescreve `calcular_preco()` (adicional de navalha ou de toalha quente), e cada forma de pagamento sobrescreve `processar_pagamento()` (o Pix tem 5% de desconto).
- **Enum:** `StatusAgendamento` padroniza os status possíveis.
- **Arquitetura:** MVC, com o acesso ao banco isolado na classe `BancoDeDados` e o controller ligando a interface às regras de negócio.

## 🛠️ Tecnologias

| Camada | Ferramenta |
| :-- | :-- |
| Linguagem | Python 3 |
| Interface gráfica | Tkinter e ttk (nativos do Python) |
| Banco de dados | SQLite, via módulo `sqlite3` (nativo, sem `pip install`) |
| Arquitetura | MVC |

## 📁 Estrutura

```text
barbearia_desk_app/
├── main.py                  # Ponto de entrada: monta Model, Controller e View
├── models/
│   ├── database.py          # Conexão, criação das tabelas e consultas SQLite
│   └── negocio.py           # Classes de domínio (Servico, FormaPagamento...)
├── controllers/
│   └── app_controller.py    # Liga a interface às regras de negócio
└── views/
    └── app_view.py          # Telas em Tkinter
```

## 🚀 Como executar

O projeto usa apenas bibliotecas padrão do Python, então não há dependências para instalar.

1. Clone o repositório:

   ```bash
   git clone https://github.com/brunocruvinell/barbearia_desk_app.git
   ```

2. Entre na pasta do projeto:

   ```bash
   cd barbearia_desk_app
   ```

3. Execute o arquivo principal:

   ```bash
   python main.py
   ```

Na primeira execução, o arquivo `barbearia.db` é criado automaticamente na raiz do projeto, já com alguns barbeiros cadastrados. Não é preciso configurar nenhum servidor de banco.
