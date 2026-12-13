from union_find import Kruskal
import time

def main():
    import sys
    caminho = sys.argv[1] if len(sys.argv) > 1 else "rede.txt"

    inicio = time.perf_counter()
    kruskal = Kruskal()
    kruskal.carregarRede(caminho)
    kruskal.executarAlgoritmo()
    print(kruskal.saidaFinal())
    tempo_total = time.perf_counter() - inicio
    print(f"Tempo de processamento: {tempo_total:.6f}")

    print("\nConsulta de conectividade (Enter vazio para sair)")
    while True:
        entrada = input("Municípios A B: ").split()
        if not entrada:
            break
        a, b = map(int, entrada)
        if not (1 <= a <= kruskal.n_vertices and 1 <= b <= kruskal.n_vertices):
            print("Município inexistente.")
            continue
        conectados = kruskal.dsu.connected(a, b)
        print("Conectados" if conectados else "Não conectados")


if __name__ == "__main__":
    main()