# Conecta Brasil

Calcula a rede de fibra óptica de menor custo entre municípios (Kruskal + Union-Find).

## Requisitos

- Python 3

## Como executar

```bash
python kruskal.py rede.txt
```

Sem argumento, lê `rede.txt`. Gera `historico.txt` e, ao final, permite consultar se dois municípios estão conectados (Enter vazio para sair).

## Gerar dados de teste

```bash
python gerador.py
```

Cria `cenario_a.txt`, `cenario_b.txt`, `cenario_c.txt` e `desconectada.txt`.

## Rodar os testes

```bash
pytest
```
