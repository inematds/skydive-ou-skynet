"""ABERTOS: o Skydive e os operadores de PC de código aberto que surgiram em dezembro de 2026.

Dados lidos em 20/12/2026 nos repositórios (README e código) pelo kit hover
(https://github.com/inematds/hover, COMPARACAO.md). Nota = raio-x daquele kit: mede se dá para CONFERIR
o código antes de instalar, não se é seguro. Nada aqui foi instalado nem rodado por nós: só lido.
"""

DATA = "20/12/2026"

OPERADORES = [
    {"chave": "skydive", "nome": "Skydive (OpenAI)", "aberto": False, "nota": None,
     "clica": {"mac": True, "windows": False, "linux": False},
     "ve": "a tela ao vivo, inteira",
     "freio": "monitor da OpenAI em 2 etapas, em tempo real; para antes de enviar e pagar",
     "custo": "ChatGPT Pro, a partir de 100 dólares por mês"},
    {"chave": "hover", "nome": "Hover", "aberto": True, "nota": 8, "repo": "github.com/inematds/hover",
     "clica": {"mac": True, "windows": False, "linux": False},
     "ve": "rótulos dos botões e texto da janela; print da tela DESLIGADO no padrão",
     "freio": "no código: 45 s para aprovar envio, compra, apagar ou acesso; Esc 2 vezes para; "
              "mexer o mouse pausa; janela anônima e campo de senha bloqueados; sem terminal; 12 passos",
     "custo": "grátis; IA pela sua assinatura (ChatGPT ou Claude), API ou local"},
    {"chave": "freefall", "nome": "FreeFall", "aberto": True, "nota": 8,
     "repo": "github.com/walidboulanouar/freefall",
     "clica": {"mac": True, "windows": False, "linux": False},
     "ve": "a tela inteira no padrão",
     "freio": "pergunta antes de enviar, apagar, pagar e digitar credenciais; Esc 2 vezes para",
     "custo": "grátis; IA por API, Codex ou local"},
    {"chave": "opensky", "nome": "OpenSky", "aberto": True, "nota": 9, "repo": "github.com/saadkamal/opensky",
     "clica": {"mac": True, "windows": True, "linux": True},
     "ve": "a tela; visão e voz podem ser locais",
     "freio": "pergunta antes de pagar, enviar, postar, apagar, instalar (decisão local); sem resposta = não; Esc para; mouse não pausa",
     "custo": "grátis; IA pelo Codex, API ou modelo local"},
    {"chave": "open-skydive-anil", "nome": "open-skydive (Anil-matcha)", "aberto": True, "nota": 9,
     "repo": "github.com/Anil-matcha/open-skydive",
     "clica": {"mac": True, "windows": False, "linux": False},
     "ve": "a tela (derivado do FreeFall)", "freio": "igual ao FreeFall",
     "custo": "grátis; IA por API, assinatura Claude ou local"},
    {"chave": "open-skydive-valen", "nome": "open-skydive (Valen-Team)", "aberto": True, "nota": 7,
     "repo": "github.com/Valen-Team/open-skydive",
     "clica": {"mac": True, "windows": False, "linux": True},
     "ve": "a tela; o modo Dual manda prints a um serviço do time",
     "freio": "3 níveis de aprovação, sempre pergunta antes de enviar, pagar, publicar e dar acesso; Esc 2 vezes",
     "custo": "grátis; IA por API, Codex ou local"},
    {"chave": "open-skydive-steelman", "nome": "open-skydive (Steelman-Labs)", "aberto": True, "nota": 9,
     "repo": "github.com/Steelman-Labs/open-skydive",
     "clica": {"mac": True, "windows": False, "linux": False},
     "ve": "a tela", "freio": "Esc 2 vezes; quem decide perguntar é o próprio modelo (sem regra local)",
     "custo": "grátis; IA por um endpoint compatível"},
]


def filtrar(sistema=None, so_abertos=False):
    if sistema and sistema not in ("mac", "windows", "linux"):
        raise ValueError("sistema: mac, windows ou linux")
    out = []
    for o in OPERADORES:
        if so_abertos and not o["aberto"]:
            continue
        if sistema and not o["clica"][sistema]:
            continue
        out.append(o)
    return out


def texto(lista, sistema=None):
    cab = f"Operadores de PC (lidos em {DATA})" + (f" que clicam no {sistema}" if sistema else "")
    linhas = [cab, ""]
    if not lista:
        linhas.append("Nenhum.")
    for o in lista:
        nota = "fechado, sem raio-x" if o["nota"] is None else f"raio-x {o['nota']}/10"
        onde = ", ".join(s for s, v in o["clica"].items() if v)
        linhas.append(f"- {o['nome']} ({nota}; clica: {onde})")
        linhas.append(f"    vê: {o['ve']}")
        linhas.append(f"    freio: {o['freio']}")
        linhas.append(f"    custo: {o['custo']}")
        if o.get("repo"):
            linhas.append(f"    código: {o['repo']}")
    linhas.append("\nO Hover é a opção aberta que o INEMA mostra: freios escritos no código que você confere, "
                  "print desligado no padrão e a sua assinatura como cérebro. Hoje só clica no Mac e não tem "
                  "instalador pronto. Kit completo: https://inematds.github.io/hover/guia/")
    linhas.append("Antes de instalar qualquer um: rode a bancada deste kit com ele.")
    return "\n".join(linhas)
