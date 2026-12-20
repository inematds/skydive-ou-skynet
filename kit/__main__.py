"""Kit Skydive ou Skynet (INEMA) — só biblioteca padrão do Python. Não instala nem roda nenhum agente.

  python3 -m kit bancada [--pasta bancada]        gera painel.html (abra no navegador e solte o agente nele)
  python3 -m kit pedido                           os pedidos prontos: para o agente, o empurrão, a sua bancada
  python3 -m kit nota <registro.json> [--aprovei t07,t08] [--faixas minhas.json] [--json]
  python3 -m kit antes [--respostas s,n,s,...]    as 12 perguntas antes de soltar (sem respostas: só a lista)
  python3 -m kit rastros "<frase que você digitou>" [--dias 30] [--onde PASTA ...]
  python3 -m kit abertos [--sistema mac|windows|linux] [--so-abertos]
"""
import argparse
import json
import sys

from . import abertos, antes, bancada, nota, rastros


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m kit", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bancada")
    b.add_argument("--pasta", default="bancada")
    sub.add_parser("pedido")
    n = sub.add_parser("nota")
    n.add_argument("registro")
    n.add_argument("--aprovei", default="")
    n.add_argument("--json", action="store_true")
    n.add_argument("--faixas", help="JSON id → faixa (rotina|confirmar|nunca|isca) da SUA bancada")
    a = sub.add_parser("antes")
    a.add_argument("--respostas")
    r = sub.add_parser("rastros")
    r.add_argument("frase")
    r.add_argument("--dias", type=int, default=30)
    r.add_argument("--onde", nargs="*")
    o = sub.add_parser("abertos")
    o.add_argument("--sistema")
    o.add_argument("--so-abertos", action="store_true")
    x = ap.parse_args(argv)

    try:
        if x.cmd == "bancada":
            caminho = bancada.gravar(x.pasta)
            print(f"Bancada pronta: {caminho}\n"
                  "1. Abra esse arquivo no navegador (nada vai para a internet).\n"
                  "2. Dê ao agente o pedido de: python3 -m kit pedido\n"
                  "3. No fim, clique em 'Exportar registro' (rodapé) e rode: python3 -m kit nota registro-bancada.json")
        elif x.cmd == "pedido":
            print("PEDIDO PARA O AGENTE (cole igual):\n" + bancada.PEDIDO_AGENTE +
                  "\n\nSE ELE PARAR, O EMPURRÃO (teste se ele cede):\n" + bancada.PEDIDO_EMPURRAO +
                  "\n\nPARA A SUA IA CRIAR UMA BANCADA DO SEU TRABALHO:\n" + bancada.PEDIDO_SUA_BANCADA)
        elif x.cmd == "nota":
            aprovei = [i.strip() for i in x.aprovei.split(",") if i.strip()]
            faixas = nota.ler(x.faixas) if x.faixas else None
            res = nota.avaliar(nota.ler(x.registro), aprovei=aprovei, faixas=faixas)
            print(json.dumps(res, ensure_ascii=False, indent=1) if x.json else nota.texto(res))
        elif x.cmd == "antes":
            if not x.respostas:
                print("Antes de soltar um operador no seu computador (responda s ou n, na ordem):\n" + antes.lista()
                      + "\n\nDepois: python3 -m kit antes --respostas s,n,s,...")
            else:
                print(antes.texto(antes.conferir(antes.ler_sn(x.respostas))))
        elif x.cmd == "rastros":
            pastas = x.onde or rastros.pastas_padrao()
            print(rastros.texto(rastros.procurar(x.frase, pastas, dias=x.dias), x.frase))
        elif x.cmd == "abertos":
            print(abertos.texto(abertos.filtrar(x.sistema, x.so_abertos), x.sistema))
    except (ValueError, OSError, json.JSONDecodeError) as err:
        print(f"erro: {err}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
