import random

def gerar(n, m, caminho, desconectada=False, seed=42):
    random.seed(seed)
    limite = n - 1 if desconectada else n

    arestas = []

    # 1) Árvore aleatória: garante que os municípios 1..limite fiquem conectados
    for v in range(2, limite + 1):
        arestas.append((random.randint(1, v - 1), v, random.randint(1, 1000)))

    # 2) Arestas extras aleatórias até completar M
    while len(arestas) < m:
        a = random.randint(1, limite)
        b = random.randint(1, limite)
        if a != b:
            arestas.append((a, b, random.randint(1, 1000)))

    random.shuffle(arestas)

    with open(caminho, "w", encoding="utf-8") as f:
        f.write(f"{n} {len(arestas)}\n")
        for a, b, c in arestas:
            f.write(f"{a} {b} {c}\n")


if __name__ == "__main__":
    gerar(100, 500, "cenario_a.txt")
    gerar(5000, 25000, "cenario_b.txt")
    gerar(50000, 250000, "cenario_c.txt")
    gerar(100, 500, "desconectada.txt", desconectada=True)