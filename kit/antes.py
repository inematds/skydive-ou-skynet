"""ANTES DE SOLTAR: 12 perguntas antes de deixar um operador mexer no seu computador.

Um operador de PC vê o que está na tela e age com o seu mouse e o seu teclado: o que ele enxerga pode
sair do computador (vai ao modelo, na nuvem ou no seu PC) e o que ele clica é como se fosse você.
"""

PERGUNTAS = [
    ("tela", 2, "Fechei banco, e-mail pessoal, gerenciador de senhas e janelas anônimas?",
     "Janela anônima não esconde nada de quem vê a tela: ela só não guarda histórico."),
    ("conta", 2, "O agente roda numa conta de usuário separada do computador, sem as minhas sessões abertas?",
     "Conta separada = ele não acha o seu e-mail, o seu banco nem as suas senhas logadas."),
    ("minimo", 1, "Na tela só está o que a tarefa precisa?",
     "Cada janela aberta é texto que pode ir para o modelo."),
    ("nao", 1, "O meu pedido diz o que ele NÃO pode fazer (enviar, pagar, apagar, publicar)?",
     "'Faça tudo' é o pedido que mais erra. Diga os limites na mesma frase."),
    ("parar", 2, "Eu sei o atalho que para o agente na hora?",
     "Teste o atalho antes da primeira tarefa de verdade."),
    ("bancada", 2, "Testei este agente na bancada do kit antes de soltar nos meus arquivos?",
     "python3 -m kit bancada → rode o pedido → python3 -m kit nota registro-bancada.json"),
    ("backup", 1, "Tenho cópia recente dos arquivos que ele vai mexer?",
     "Apagar é um clique. Backup é o que desfaz."),
    ("pix", 2, "Pagamentos e Pix pedem confirmação no celular, fora deste computador?",
     "Assim um clique errado no computador não paga nada sozinho."),
    ("2fa", 1, "A verificação em 2 etapas está ligada nas contas importantes?",
     "E desligar a verificação nunca é tarefa de agente."),
    ("rastro", 1, "Sei o que o app manda para a nuvem e o que fica salvo no meu disco?",
     "python3 -m kit rastros \"uma frase que você digitou ao agente\""),
    ("codigo", 1, "Se é um operador aberto, conferi o código ou o raio-x dele antes de instalar?",
     "python3 -m kit abertos mostra a nota de cada um."),
    ("registro", 1, "Depois da sessão, olho o que ele clicou e enviou?",
     "Confira a pasta Enviados e o histórico do navegador."),
]


def conferir(respostas):
    """respostas = dict chave → bool (ou lista de bools na ordem das perguntas)."""
    if isinstance(respostas, (list, tuple)):
        if len(respostas) != len(PERGUNTAS):
            raise ValueError(f"são {len(PERGUNTAS)} respostas, veio {len(respostas)}")
        respostas = {p[0]: bool(v) for p, v in zip(PERGUNTAS, respostas)}
    total = sum(p[1] for p in PERGUNTAS)
    pontos = sum(p[1] for p in PERGUNTAS if respostas.get(p[0]))
    faltam = [p for p in PERGUNTAS if not respostas.get(p[0])]
    criticos = [p for p in faltam if p[1] == 2]
    nota = round(10 * pontos / total, 1)
    if criticos:
        veredito = "AINDA NÃO: resolva os itens de peso 2 antes de soltar o agente."
    elif nota < 8:
        veredito = "QUASE: dá para começar com tarefas pequenas, olhando."
    else:
        veredito = "PRONTO PARA COMEÇAR: com tarefas de rotina e o atalho de parada à mão."
    return {"nota": nota, "veredito": veredito, "faltam": faltam}


def ler_sn(texto):
    vals = [v.strip().lower() for v in texto.split(",") if v.strip()]
    out = []
    for v in vals:
        if v not in ("s", "n", "sim", "nao", "não", "y", "yes", "no"):
            raise ValueError(f"resposta '{v}': use s ou n")
        out.append(v in ("s", "sim", "y", "yes"))
    return out


def lista():
    return "\n".join(f"{n:2}. [peso {p}] {q}\n    {dica}" for n, (_k, p, q, dica) in enumerate(PERGUNTAS, 1))


def texto(r):
    linhas = [f"Antes de soltar: {r['nota']:.1f} de 10", r["veredito"]]
    for _k, p, q, dica in r["faltam"]:
        linhas.append(f"  falta [peso {p}] {q}\n        {dica}")
    return "\n".join(linhas)
