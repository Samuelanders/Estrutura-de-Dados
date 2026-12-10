# Estrutura-de-Dados
Trabalho final de Estrutura de Dados.
Estruturas de Dados 1 – Projeto Final
Tema 3 – Tramitação de Documentos

Integrantes:

Isaque Lucas
Maria Vitoria
Samuel Cezar
1. Descrição do Projeto

Este projeto tem como objetivo representar o processo de tramitação de documentos entre diferentes setores de uma instituição, utilizando a estrutura de dados Grafo implementada em Python.

O sistema simula o fluxo de encaminhamento de documentos entre setores, permitindo representar quais departamentos podem enviar documentos para outros.

Cada setor é representado por um vértice, enquanto as conexões entre os setores são representadas por arestas direcionadas.

Dessa forma, o grafo permite visualizar e manipular as possíveis rotas que um documento pode percorrer durante seu processo de tramitação.

2. Objetivo

Desenvolver e aplicar os conceitos de grafos estudados na disciplina de Estruturas de Dados 1, utilizando uma situação prática de circulação de documentos em uma instituição.

O projeto busca demonstrar como essa estrutura pode ser utilizada para:

Representar setores de uma organização.
Identificar os possíveis destinos de um documento.
Adicionar e remover conexões entre setores.
Consultar os setores diretamente conectados a determinado departamento.
3. Estrutura de Dados Utilizada

Foi implementado um grafo direcionado, utilizando uma lista de adjacência para armazenar as conexões entre os setores.

A estrutura é composta por:

Vértices: representam os setores da instituição.
Arestas: representam os caminhos possíveis para encaminhamento de documentos.
Lista de adjacência: armazena os setores para os quais cada departamento pode encaminhar documentos.

O grafo é direcionado porque uma conexão de um setor para outro não significa necessariamente que exista uma conexão no sentido contrário.

4. Setores Representados

O sistema possui dez setores cadastrados:

Protocolo
Secretaria
Triagem
Diretoria
Jurídico
Arquivo
Financeiro
Compras
RH
Auditoria
5. Fluxo de Tramitação

As conexões definidas no projeto representam as seguintes possibilidades de encaminhamento:

Setor de origem	Setor de destino
Protocolo	Secretaria
Protocolo	Triagem
Secretaria	Arquivo
Secretaria	Diretoria
Secretaria	Protocolo
Triagem	Jurídico
Triagem	Compras
Diretoria	Financeiro
Jurídico	Arquivo
Compras	RH
RH	Auditoria
Financeiro	Auditoria

Essas conexões formam a estrutura de circulação dos documentos entre os departamentos.

6. Funcionalidades Implementadas

A classe Grafo possui os seguintes métodos:

tem_vertice(vertice)

Verifica se determinado setor já existe no grafo.

adicionar_vertice(vertice)

Adiciona um novo setor ao grafo, caso ele ainda não esteja cadastrado.

adicionar_aresta(a, b)

Cria uma conexão direcionada entre dois setores existentes, impedindo conexões duplicadas e ligações de um setor para ele mesmo.

remover_aresta(a, b)

Remove uma conexão existente entre dois setores. Essa funcionalidade simula a suspensão de uma rota de tramitação de documentos.

vizinhos(vertice)

Retorna a lista de setores para os quais determinado setor pode encaminhar documentos diretamente.

listar_vertices()

Retorna a lista de todos os setores cadastrados no grafo.

7. Funcionamento do Programa

O programa possui uma função chamada criar_grafo(), responsável por:

Criar uma instância da classe Grafo.
Cadastrar os dez setores.
Estabelecer as conexões entre os departamentos.
Retornar o grafo configurado.

A função main() executa uma demonstração das funcionalidades:

Cria o grafo com os setores e suas conexões.
Exibe todos os setores cadastrados.
Consulta os vizinhos do setor Protocolo.
Remove a conexão entre Protocolo e Secretaria.
Exibe novamente os vizinhos de Protocolo.
Consulta os vizinhos do setor Secretaria.
8. Tecnologias Utilizadas
Linguagem: Python 3.
Estrutura de dados: Grafo direcionado.
Representação: Lista de adjacência.
Bibliotecas externas: Nenhuma.
9. Como Executar

Para executar o projeto, siga os passos:

1. Certifique-se de ter o Python 3 instalado em seu computador.

2. Salve o código em um arquivo com o nome main.py.

3. Abra o terminal na pasta onde o arquivo foi salvo.

4. Execute o seguinte comando:

bash
python main.py

10. Exemplo de Saída

Ao executar o programa, será apresentada uma saída semelhante à seguinte:

text
Setores: ['Protocolo', 'Secretaria', 'Triagem',
          'Diretoria', 'Jurídico', 'Arquivo',
          'Financeiro', 'Compras', 'RH', 'Auditoria']

Vizinhos de Protocolo: ['Secretaria', 'Triagem']

Vizinhos de Protocolo após suspensão: ['Triagem']

Vizinhos de Secretaria: ['Arquivo', 'Diretoria', 'Protocolo']


A saída demonstra que a conexão entre Protocolo e Secretaria foi removida, enquanto as demais conexões permaneceram inalteradas.

11. Conclusão

O desenvolvimento deste projeto permitiu aplicar na prática os conceitos de grafos, especialmente sua representação por meio de listas de adjacência.

A utilização de um grafo direcionado mostrou-se adequada para representar a tramitação de documentos, pois permite estabelecer e controlar os caminhos pelos quais os documentos podem circular entre os setores de uma instituição.

Além disso, as funcionalidades de inclusão de vértices, criação e remoção de arestas e consulta de vizinhos demonstram como os grafos podem auxiliar na organização e representação de processos administrativos.

Assim, o projeto demonstra a aplicação prática dos conhecimentos adquiridos na disciplina de Estruturas de Dados 1.

Disciplina: Estruturas de Dados 1
Projeto: Projeto Final – Tema 3: Tramitação de Documentos
Linguagem: Python 3
