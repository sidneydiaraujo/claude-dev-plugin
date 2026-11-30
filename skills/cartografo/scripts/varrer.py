"""Varre um repositório e diz o tamanho de cada arquivo em tokens (estimativa), sem ler segredo.

Uso: python -I varrer.py <pasta> [--json] [--orcamento 300000] [--desde <commit>]

- Usa `git ls-files` quando é repositório (respeita o .gitignore); senão, percorre a pasta pulando
  dependências e builds.
- Tokens ~= caracteres / 4 (sem tiktoken: sem dependência e sem rede).
- Nunca abre .env, chaves, certificados nem bancos; só lista que existem.
- Agrupa por pasta em lotes de até --orcamento tokens: cada lote vira um subagente leitor.
- --desde <commit>: lista só os arquivos mudados desde aquele commit (modo atualização).
Inspirado no scan-codebase.py do kingbootoshi/cartographer (licença MIT).
"""
import argparse
import json
import os
import re
import subprocess
import sys

PULAR_PASTA = {".git", "node_modules", "dist", "build", "out", "bin", "obj", ".next", ".venv", "venv",
               "__pycache__", ".idea", ".vs", ".vscode", "coverage", "target", ".angular", ".cache"}
SEGREDO = re.compile(r"(^|[/\\])(\.env(\..*)?|.*\.(pem|key|pfx|p12|crt|cer)|id_rsa.*|secrets?\.json|"
                     r"appsettings\.(Development|Local)\.json|.*\.(db|sqlite|sqlite3))$", re.I)
BINARIO = re.compile(r"\.(png|jpe?g|gif|webp|ico|svg|pdf|zip|gz|7z|exe|dll|so|dylib|woff2?|ttf|otf|eot|"
                     r"mp[34]|mov|wav|xlsx?|docx?|pptx?|lock|bin|class|jar|pyc)$", re.I)
TERCEIROS = re.compile(r"(^|/)(vendor|vendors|third[_-]?party|lib/external)/|\.min\.(js|css)$|-lock\.json$", re.I)
MAX_BYTES = 400_000


def listar(raiz, desde=None):
    try:
        if desde:
            saida = subprocess.run(["git", "diff", "--name-only", desde, "HEAD"], cwd=raiz,
                                   capture_output=True, text=True, check=True).stdout
        else:
            saida = subprocess.run(["git", "ls-files"], cwd=raiz, capture_output=True, text=True,
                                   check=True).stdout
        return [l for l in saida.splitlines() if l and os.path.isfile(os.path.join(raiz, l))]
    except (OSError, subprocess.CalledProcessError):
        arquivos = []
        for pasta, subpastas, nomes in os.walk(raiz):
            subpastas[:] = [s for s in subpastas if s not in PULAR_PASTA and not s.startswith(".")]
            for n in nomes:
                arquivos.append(os.path.relpath(os.path.join(pasta, n), raiz).replace("\\", "/"))
        return arquivos


def medir(raiz, arquivos):
    lidos, pulados = [], []
    for rel in sorted(arquivos):
        if SEGREDO.search(rel):
            pulados.append({"arquivo": rel, "motivo": "segredo ou banco: não ler"})
            continue
        if BINARIO.search(rel):
            pulados.append({"arquivo": rel, "motivo": "binário"})
            continue
        if TERCEIROS.search(rel):
            pulados.append({"arquivo": rel, "motivo": "código de terceiros"})
            continue
        caminho = os.path.join(raiz, rel)
        tamanho = os.path.getsize(caminho)
        if tamanho > MAX_BYTES:
            pulados.append({"arquivo": rel, "motivo": f"grande ({tamanho // 1024} KB)"})
            continue
        try:
            with open(caminho, encoding="utf-8", errors="replace") as f:
                texto = f.read()
        except OSError:
            continue
        lidos.append({"arquivo": rel, "tokens": max(1, len(texto) // 4), "linhas": texto.count("\n") + 1})
    return lidos, pulados


def agrupar(lidos, orcamento):
    por_pasta = {}
    for item in lidos:
        partes = item["arquivo"].split("/")
        chave = "/".join(partes[:2]) if len(partes) > 2 else (partes[0] if len(partes) > 1 else ".")
        por_pasta.setdefault(chave, []).append(item)
    lotes, atual, soma = [], [], 0
    for pasta in sorted(por_pasta, key=lambda p: -sum(i["tokens"] for i in por_pasta[p])):
        total = sum(i["tokens"] for i in por_pasta[pasta])
        if atual and soma + total > orcamento:
            lotes.append({"pastas": atual, "tokens": soma})
            atual, soma = [], 0
        atual.append(pasta)
        soma += total
    if atual:
        lotes.append({"pastas": atual, "tokens": soma})
    return lotes


def main():
    p = argparse.ArgumentParser()
    p.add_argument("raiz")
    p.add_argument("--json", action="store_true")
    p.add_argument("--orcamento", type=int, default=300_000)
    p.add_argument("--desde")
    a = p.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    raiz = os.path.abspath(a.raiz)
    lidos, pulados = medir(raiz, listar(raiz, a.desde))
    lotes = agrupar(lidos, a.orcamento)
    total = sum(i["tokens"] for i in lidos)
    if a.json:
        json.dump({"raiz": raiz, "arquivos": len(lidos), "tokens": total, "lotes": lotes,
                   "pulados": pulados, "lista": lidos}, sys.stdout, ensure_ascii=True, indent=1)
        return
    print(f"{len(lidos)} arquivos, ~{total:,} tokens, {len(lotes)} lote(s) de leitura")
    for n, lote in enumerate(lotes, 1):
        print(f"  lote {n}: ~{lote['tokens']:,} tokens -> {', '.join(lote['pastas'])}")
    maiores = sorted(lidos, key=lambda i: -i["tokens"])[:10]
    print("maiores:", ", ".join(f"{i['arquivo']} (~{i['tokens']:,})" for i in maiores))
    if pulados:
        print(f"{len(pulados)} pulados (ex.: {', '.join(x['arquivo'] + ' = ' + x['motivo'] for x in pulados[:4])})")


if __name__ == "__main__":
    main()
