#!/usr/bin/env python3
"""Calcula a maturidade em IA de uma escola a partir das respostas (CSV).

Uso:
    python3 calcular_maturidade.py respostas.csv [--saida output/] [--min-turma 10]

Colunas: publico (aluno|professor|gestao), turma, e itens A1..A15, P1..P15,
G1..G10 com valores 1-5 (células vazias são ignoradas).
Mapeamento em references/dimensoes.md.
"""
import argparse
import csv
import json
import os
import sys
from collections import defaultdict
from statistics import mean

DIMENSOES = {
    "LIT": "Conhecimento e literacia",
    "USO": "Uso pedagógico e prático",
    "ETI": "Pensamento crítico e ética",
    "CUL": "Regras e cultura escolar",
    "INF": "Infraestrutura e acesso",
}
ORDEM = list(DIMENSOES)


def mapa_itens():
    m = {}
    for prefixo in ("A", "P"):  # 15 itens, 3 por dimensão
        for i in range(15):
            m[f"{prefixo}{i + 1}"] = ORDEM[i // 3]
    for i in range(10):  # gestão: 10 itens, 2 por dimensão
        m[f"G{i + 1}"] = ORDEM[i // 2]
    return m


ITENS = mapa_itens()
NIVEIS = [(1.8, 1, "Inicial"), (2.6, 2, "Curioso"), (3.4, 3, "Em desenvolvimento"),
          (4.2, 4, "Integrado"), (5.0, 5, "Referência")]
PUBLICOS = {"aluno": "Alunos", "professor": "Professores", "gestao": "Gestão"}


def nivel(media):
    for limite, n, nome in NIVEIS:
        if media <= limite + 1e-9:
            return n, nome
    return 5, "Referência"


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def valor(v):
    v = (v or "").strip()
    if not v:
        return None
    n = float(v.replace(",", "."))
    if not 1 <= n <= 5:
        raise ValueError(f"valor fora da escala 1-5: {v}")
    return n


def medias_respondente(linha):
    por_dim = defaultdict(list)
    for item, dim in ITENS.items():
        if item in linha:
            n = valor(linha[item])
            if n is not None:
                por_dim[dim].append(n)
    return {d: mean(v) for d, v in por_dim.items()}


def agrega(lista):
    out = {}
    for d in ORDEM:
        vals = [r[d] for r in lista if d in r]
        if vals:
            out[d] = round(mean(vals), 2)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("respostas")
    ap.add_argument("--saida", default="output")
    ap.add_argument("--min-turma", type=int, default=10,
                    help="mínimo de respostas para exibir uma turma separadamente")
    args = ap.parse_args()

    linhas = ler(args.respostas)
    if not linhas:
        sys.exit("Arquivo sem respostas.")

    por_publico = defaultdict(list)
    por_turma = defaultdict(list)
    todas = []
    for l in linhas:
        pub = (l.get("publico") or "").strip().lower()
        if pub not in PUBLICOS:
            sys.exit(f"Público inválido: '{pub}' (use aluno, professor ou gestao)")
        m = medias_respondente(l)
        if not m:
            continue
        por_publico[pub].append(m)
        todas.append(m)
        if pub == "aluno":
            por_turma[(l.get("turma") or "sem turma").strip()].append(m)

    geral_dim = agrega(todas)
    geral = round(mean(geral_dim.values()), 2)
    n_geral, nome_geral = nivel(geral)

    resultado = {
        "respostas": len(todas),
        "geral": {"media": geral, "nivel": n_geral, "nome_nivel": nome_geral, "dimensoes": geral_dim},
        "por_publico": {PUBLICOS[p]: {"n": len(v), "dimensoes": agrega(v)} for p, v in por_publico.items()},
        "por_turma": {},
        "turmas_agregadas": [],
    }
    for t, v in sorted(por_turma.items()):
        if len(v) >= args.min_turma:
            resultado["por_turma"][t] = {"n": len(v), "dimensoes": agrega(v)}
        else:
            resultado["turmas_agregadas"].append(t)

    fracas = sorted(geral_dim.items(), key=lambda x: x[1])[:3]
    resultado["dimensoes_mais_fracas"] = [DIMENSOES[d] for d, _ in fracas]

    alunos = resultado["por_publico"].get("Alunos", {}).get("dimensoes", {})
    profs = resultado["por_publico"].get("Professores", {}).get("dimensoes", {})
    resultado["divergencias_alunos_professores"] = {
        DIMENSOES[d]: round(alunos[d] - profs[d], 2)
        for d in ORDEM if d in alunos and d in profs and abs(alunos[d] - profs[d]) > 1
    }

    os.makedirs(args.saida, exist_ok=True)
    with open(os.path.join(args.saida, "resultado.json"), "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)

    with open(os.path.join(args.saida, "resumo.md"), "w", encoding="utf-8") as f:
        f.write("# Resumo do assessment de maturidade em IA\n\n")
        f.write(f"**Respostas válidas:** {len(todas)}  \n")
        f.write(f"**Nível geral:** {n_geral} · {nome_geral} (média {geral:.2f})\n\n")
        cab = ["Dimensão", "Geral"] + list(resultado["por_publico"].keys())
        f.write("| " + " | ".join(cab) + " |\n|" + "---|" * len(cab) + "\n")
        for d in ORDEM:
            linha = [DIMENSOES[d], f"{geral_dim.get(d, float('nan')):.2f}"]
            for p in resultado["por_publico"].values():
                v = p["dimensoes"].get(d)
                linha.append(f"{v:.2f}" if v is not None else "–")
            f.write("| " + " | ".join(linha) + " |\n")
        f.write("\n**Dimensões mais fracas:** " + ", ".join(resultado["dimensoes_mais_fracas"]) + "\n")
        if resultado["divergencias_alunos_professores"]:
            f.write("\n**Percepções divergentes (alunos − professores > 1 ponto):** ")
            f.write(", ".join(f"{k} ({v:+.2f})" for k, v in resultado["divergencias_alunos_professores"].items()) + "\n")
        if resultado["turmas_agregadas"]:
            f.write(f"\nTurmas com menos de {args.min_turma} respostas foram agregadas: "
                    + ", ".join(resultado["turmas_agregadas"]) + "\n")

    print(f"Nível geral {n_geral} · {nome_geral} ({geral:.2f}) — {len(todas)} respostas")
    print("Arquivos em", args.saida)


if __name__ == "__main__":
    main()
