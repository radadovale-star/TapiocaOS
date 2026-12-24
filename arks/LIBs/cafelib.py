versao_atual = "1.0"
setas = "tapiocaOS:~$ "

def help():
        return rf"""
help ~> mostra os comandos
exit ~> sai do sistema :(
info ~> mostra infos do sistema
clear ~> limpa a tela
calc ~> use (calch) para saber mais!
{setas}
"""


def info():
        return rf"""
    Sistema Criado por: Rada
    Criado em 24/12/26
    Versão: {versao_atual}

    i use TapiocaOS btw
    {setas}
    """

def calc(expressao):
    try:
        resultado = eval(expressao, {"__builtins__": {}}, {})
        return str(resultado)

    except Exception:
        return "Erro: expressão inválida."

def calch():
      return "Para usar a calc, use como calc [numero] [operaçao] [numero]!"


