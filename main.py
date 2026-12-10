'''

Estruturas de Dados 1 - Projeto final
Isaque Lucas, Maria Vitoria, Samuel Cezar

Tema 3 - Tramitação de Documentos

'''

class Grafo:
    def __init__(self):
        self._adj = {}

    def tem_vertice(self, vertice):
        return vertice in self._adj

    def adicionar_vertice(self, vertice):
        if self.tem_vertice(vertice):
            return False
        self._adj[vertice] = []
        return True

    def adicionar_aresta(self, a, b):
        if not self.tem_vertice(a) or not self.tem_vertice(b):
            return False
        if a == b or b in self._adj[a]:
            return False
        self._adj[a].append(b)
        return True

    def remover_aresta(self, a, b):
        if not self.tem_vertice(a) or not self.tem_vertice(b):
            return False
        if b not in self._adj[a]:
            return False
        self._adj[a].remove(b)
        return True

    def vizinhos(self, vertice):
        return list(self._adj[vertice])
        
    def listar_vertices(self):
        return list(self._adj)

def criar_grafo():
    grafo = Grafo()

    setores = [
        "Protocolo",
        "Secretaria",
        "Triagem",
        "Diretoria",
        "Jurídico",
        "Arquivo",
        "Financeiro",
        "Compras",
        "RH",
        "Auditoria"
    ]

    for setor in setores:
        grafo.adicionar_vertice(setor)

    grafo.adicionar_aresta("Protocolo", "Secretaria")
    grafo.adicionar_aresta("Protocolo", "Triagem")
    grafo.adicionar_aresta("Secretaria", "Arquivo")
    grafo.adicionar_aresta("Secretaria", "Diretoria")
    grafo.adicionar_aresta("Secretaria", "Protocolo")
    grafo.adicionar_aresta("Triagem", "Jurídico")
    grafo.adicionar_aresta("Triagem", "Compras")
    grafo.adicionar_aresta("Diretoria", "Financeiro")
    grafo.adicionar_aresta("Jurídico", "Arquivo")
    grafo.adicionar_aresta("Compras", "RH")
    grafo.adicionar_aresta("RH", "Auditoria")
    grafo.adicionar_aresta("Financeiro", "Auditoria")

    return grafo



def main():
    grafo = criar_grafo()
    
    print("Setores:", grafo.listar_vertices())

    print("Vizinhos de Protocolo:", grafo.vizinhos("Protocolo"))
    
    grafo.remover_aresta("Protocolo", "Secretaria")
    
    print("Vizinhos de Protocolo após suspensão:", grafo.vizinhos("Protocolo"))
    
    print("Vizinhos de Secretaria:", grafo.vizinhos("Secretaria"))
          
if __name__ == "__main__":
    main()