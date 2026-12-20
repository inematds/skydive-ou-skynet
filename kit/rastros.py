"""RASTROS: procura no SEU disco onde ficou guardado o que você pediu a um agente.

Você dá uma frase que digitou ao agente; o kit procura essa frase nos arquivos das pastas de dados dos apps,
modificados nos últimos N dias. Só LÊ: não apaga, não move, não manda nada para lugar nenhum.
Serve para qualquer app (Skydive, Hover, FreeFall…): o que achar, você decide se apaga.
"""
import os
import sys
import time

TETO_ARQUIVO = 20 * 1024 * 1024   # pula arquivo maior que 20 MB
TETO_ARQUIVOS = 200_000           # para depois de olhar tantos arquivos
PULAR = {"node_modules", ".git", "__pycache__", "Photos Library.photoslibrary", "Music", "Movies"}


def pastas_padrao(sistema=None, casa=None):
    casa = casa or os.path.expanduser("~")
    sistema = sistema or ("mac" if sys.platform == "darwin" else "windows" if os.name == "nt" else "linux")
    if sistema == "mac":
        sub = ["Library/Application Support", "Library/Caches", "Library/Logs", "Library/Containers",
               "Library/Group Containers"]
    elif sistema == "windows":
        sub = ["AppData/Roaming", "AppData/Local"]
    else:
        sub = [".config", ".cache", ".local/share", ".local/state"]
    return [os.path.join(casa, s) for s in sub if os.path.isdir(os.path.join(casa, s))]


def procurar(frase, pastas, dias=30, agora=None):
    if len(frase.strip()) < 6:
        raise ValueError("use uma frase com pelo menos 6 letras, para não achar tudo")
    agora = agora or time.time()
    limite = agora - dias * 86400
    alvos = [frase.encode("utf-8"), frase.encode("utf-16-le")]
    achados, vistos = [], 0
    for raiz in pastas:
        for base, dirs, arqs in os.walk(raiz, onerror=lambda e: None):
            dirs[:] = [d for d in dirs if d not in PULAR]
            for nome in arqs:
                if vistos >= TETO_ARQUIVOS:
                    return {"achados": achados, "vistos": vistos, "parou": True}
                caminho = os.path.join(base, nome)
                try:
                    st = os.stat(caminho, follow_symlinks=False)
                except OSError:
                    continue
                if not os.path.isfile(caminho) or os.path.islink(caminho):
                    continue
                if st.st_mtime < limite or st.st_size > TETO_ARQUIVO or st.st_size == 0:
                    continue
                vistos += 1
                try:
                    with open(caminho, "rb") as f:
                        dados = f.read()
                except OSError:
                    continue
                if any(a in dados for a in alvos):
                    achados.append({"arquivo": caminho, "bytes": st.st_size,
                                    "dias": round((agora - st.st_mtime) / 86400, 1)})
    return {"achados": achados, "vistos": vistos, "parou": False}


def texto(r, frase):
    linhas = [f"Procurei \"{frase}\" em {r['vistos']} arquivos."]
    if r["parou"]:
        linhas.append(f"Parei em {TETO_ARQUIVOS} arquivos: use --onde para uma pasta menor.")
    if not r["achados"]:
        linhas.append("Não achei a frase nas pastas de dados dos apps.")
    for a in sorted(r["achados"], key=lambda x: x["dias"]):
        linhas.append(f"  {a['arquivo']}  ({a['bytes']} bytes, mexido há {a['dias']} dias)")
    if r["achados"]:
        linhas.append("Esses arquivos guardam o que você pediu. Antes de apagar, feche o app; "
                      "apagar pode tirar o histórico dele.")
    return "\n".join(linhas)
