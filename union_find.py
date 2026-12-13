class Kruskal():
    def __init__(self):
        self.n_vertices = 0
        self.n_arestas = 0
        self.arestas_registradas = []
        self.arestas_selecionadas = []
        self.vertices = set()
        self.custo_total_minimo = 0
        self.situacao = "EM ANALISE"
        self.dsu = None


    def carregarRede(self, caminho):
        with open(caminho, encoding="utf-8") as arquivo:
            self.n_vertices, self.n_arestas = map(int, arquivo.readline().split())
            for linha in arquivo:
                aresta = tuple(map(int, linha.split()))

                if aresta:
                    self.arestas_registradas.append(aresta)

            self.vertices = range(1, self.n_vertices + 1)


    def executarAlgoritmo(self, caminho_historico="historico.txt"):
        self.dsu = DisjointSet(self.vertices)
        self._ordenarArestasPorPeso()

        with open(caminho_historico, "w", encoding="utf-8") as historico:
            for x, y, custo in self.arestas_registradas:
                if self.dsu.quant_conjuntos == 1:
                    break
                uniao = self.dsu.union(x, y)
                if uniao:
                    self.custo_total_minimo += custo
                    self.arestas_selecionadas.append((x, y, custo))
                    historico.write(f"Conexao: {x} - {y}\nCusto: {custo}\nGrupos independentes restantes: {self.dsu.quant_conjuntos}\n\n")

        self.situacao = "REDE COMPLETAMENTE CONECTADA" if self.dsu.quant_conjuntos == 1 else "INVIAVEL"
        

    def _ordenarArestasPorPeso(self):
        self.arestas_registradas = sorted(self.arestas_registradas, key=lambda x: x[2])

    
    def _calcularCustoDeTodasConexoes(self):
        return sum(c for _, _, c in self.arestas_registradas)


    def saidaFinal(self):
            custo_total = self._calcularCustoDeTodasConexoes()
            economia = custo_total - self.custo_total_minimo
            percentual = economia / custo_total if custo_total else 0
    
            linhas = [
                "=== CONECTA BRASIL ===",
                "",
                f"Municípios analisados: {self.n_vertices}",
                f"Conexões disponíveis: {self.n_arestas}",
                "",
                "Conexões selecionadas:",
                "",
            ]
    
            for x, y, custo in self.arestas_selecionadas:
                linhas.append(f"{x} - {y} | Custo: {custo}")
    
            linhas += [
                "",
                "-" * 28,
                "",
                f"Total de conexões: {len(self.arestas_selecionadas)}",
                f"Custo total: {self.custo_total_minimo}",
                "",
            ]
    
            if self.situacao == "REDE COMPLETAMENTE CONECTADA":
                linhas += [
                    f"Custo de todas as conexões: {custo_total}",
                    f"Economia obtida: {economia}",
                    "Economia percentual: " + f"{percentual:.2%}".replace(".", ","),
                    "",
                ]
            else:
                linhas.append("Grupos isolados:")
                for i, grupo in enumerate(self.dsu.grupos(), 1):
                    linhas.append(f"Grupo {i}: {grupo}")
                linhas.append("")
    
            linhas.append(f"Situação: {self.situacao}")
            return "\n".join(linhas)


class DisjointSet():
    def __init__(self, itens):
        self.elementos = self._retirarRepetidos(itens)
        self.quant_elementos = len(self.elementos)

        self.identificadores = dict(zip(self.elementos, [i for i in range(self.quant_elementos)]))

        self.pais = [i for i in range(self.quant_elementos)]
        self.rank = [0 for _ in self.elementos]
        self.quant_conjuntos = self.quant_elementos


    def find(self, item):
        raiz_indice = self._convertorItemRaiz(item)
        raiz_traduzida = self._convertorRaizItem(raiz_indice)
        return raiz_traduzida


    def union(self, item1, item2):
        rx = self._convertorItemRaiz(item1)
        ry = self._convertorItemRaiz(item2)

        if rx == ry:
            return False

        rx_rank = self.rank[rx]
        ry_rank = self.rank[ry]

        if rx_rank == ry_rank:
            self.rank[rx] += 1
            self.pais[ry] = rx
        elif rx_rank > ry_rank:
            self.pais[ry] = rx
        else:
            self.pais[rx] = ry

        self.quant_conjuntos -= 1
        return True
    

    def connected(self, item1, item2):
        rx = self._convertorItemRaiz(item1)
        ry = self._convertorItemRaiz(item2)

        return rx == ry


    def _find(self, posicao):
        posicao_atual = posicao
        posicao_pai = self.pais[posicao_atual]

        while posicao_pai != posicao_atual:
            posicao_atual = posicao_pai
            posicao_pai = self.pais[posicao_atual]

        raiz = posicao_pai
        posicao_atual = posicao

        while posicao_atual != raiz:
            posicao_pai = self.pais[posicao_atual]
            self.pais[posicao_atual] = raiz
            posicao_atual = posicao_pai

        return raiz


    def _convertorItemRaiz(self, item):
        posicao = self.identificadores[item]
        raiz = self._find(posicao)
        return raiz


    def _convertorRaizItem(self, indice):
        return self.elementos[indice]


    def grupos(self):
        g = {}
        for e in self.elementos:
            g.setdefault(self.find(e), []).append(e)
        return list(g.values())

    @staticmethod
    def _retirarRepetidos(itens):
        lista_final = []
        ja_vistos = set()
        for i in itens:
            if i not in ja_vistos:
                lista_final.append(i)
                ja_vistos.add(i)
        return lista_final

