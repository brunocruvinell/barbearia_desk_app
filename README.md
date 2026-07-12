✂️ Sistema de Gestão de Barbearia - Desk App III (MVC + Banco de Dados)

Repositório destinado ao projeto prático de Programação Orientada a Objetos (Engenharia de Software - UnB). O objetivo deste sistema é aplicar os conceitos arquiteturais e pilares da orientação a objetos no desenvolvimento de uma aplicação Desktop utilizando Python, interface gráfica (Tkinter) e persistência de dados.

🆕 O que mudou na Versão III?

Esta versão traz duas atualizações estruturais massivas:

Banco de Dados Relacional: O sistema deixou de usar armazenamento em memória (volátil) e passou a persistir clientes, barbeiros e agendamentos utilizando SQLite.

Arquitetura MVC Modular: O código foi refatorado e dividido em diretórios (models, views, controllers), isolando completamente a lógica de negócio e o acesso aos dados da interface gráfica, facilitando a manutenção e escalabilidade.

🏗️ Modelagem do Sistema (Diagrama UML)

O diagrama abaixo ilustra a estrutura de classes, atributos, métodos, relações entre as entidades e a camada de persistência.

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


🧠 Pilares da Orientação a Objetos Aplicados

Este projeto foi estruturado para atender aos 5 requisitos fundamentais, além de introduzir conceitos de persistência e separação de responsabilidades:

Herança: Aplicada na abstração de Pessoa e Servico.

Polimorfismo: Implementado através da sobrescrita do método calcular_preco() e nas regras de pagamento.

Composição e Agregação: Relação estrita entre Barbearia e os seus elementos.

Associação: Relações de interação mútua onde o Agendamento conhece as instâncias.

Padrões Adicionais: Utilização do padrão MVC (Model-View-Controller) para separar as regras de interface das lógicas de negócio, e do padrão DAO para isolar as operações de CRUD no banco de dados.

🛠️ Tecnologias Utilizadas

Linguagem: Python 3.x

Interface Gráfica: Tkinter e ttk (Bibliotecas nativas)

Banco de Dados: SQLite

Conector: sqlite3 (Nativo do Python, dispensa instalações externas via pip)

Estruturação: MVC (Model-View-Controller)

🚀 Como Executar o Projeto

A execução do projeto é extremamente simples, pois utiliza apenas bibliotecas padrão do Python.

Clone o repositório na sua máquina:

git clone [https://github.com/brunocruvinell/barbearia_desk_app.git](https://github.com/brunocruvinell/barbearia_desk_app.git)


Aceda à pasta do projeto:

cd barbearia_desk_app


Configuração Automática do Banco de Dados:
O sistema utiliza SQLite nativo. O ficheiro barbearia.db será criado automaticamente na raiz do projeto na primeira vez que o sistema for executado, já populado com alguns dados iniciais (barbeiros). Não precisa de configurar nenhum servidor.

Execute o ficheiro principal:

python main.py


💡 Dica de Desenvolvimento:
Para explorar os dados guardados no banco de dados, recomendamos o uso de extensões como SQLite Viewer diretamente no VS Code.

Desenvolvido por Bruno e Gabriel