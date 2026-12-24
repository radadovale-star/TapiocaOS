# Sistema osDEV 
import json
import random
import os
import time
import urllib.request
import sys
from pathlib import Path
versao_atual = "Golden Gate 1.5"
arquivo = "usuario.json"
seta = "tapiocaOS:~$ "
setaW = "READ-osdev:~$ "
barra = "=========================================================================================================="
def espera():
    print("\nAperte ENTER para continuar...")
    input()

def p(texto):
    print(texto)

def term(terminals):
    os.system(terminals)

def calc(num1, op, num2):
    while True:
        if op == "/":
            print(f"O Resultado foi.. {num1 / num2}")
            break
        elif op == "*":
            print(f"O Resultado foi.. {num1 * num2}")
            break
        elif op == "-":
            print(f"O Resultado foi.. {num1 - num2}")
            break
        elif op == "+":
            print(f"O Resultado foi.. {num1 + num2}")
            break
        else:
            print("Opção invalida.")

def tempo(segs):
    time.sleep(segs)

def ins():
    inss = r"""     
================================
           osDEV
================================
"""

    digitar(inss, 0.05)

def limpar():
    term("cls" if os.name == "nt" else "clear")


def help():
    print(r"""
    echo ~> Mostra um texto(str) na tela
    clear ~> Limpa a tela
    exit ~> Sai do sistema :(
    help ~> Mostra os comandos que você pode usar
    info ~> Informaçoes do OS
    calc ~> Calculadora
    terminal ~> use o terminal do seu pc dentro de osDEV [Cuidado!]
    ppt ~> pedra,papel tesoura
    cr ~> Jogue As Correntes de Roma, via osDEV
    per ~> Calcule o perimetro
    area ~> Calcula a área de um retângulo
    areac ~> Calcula a area de um circulo
    per ~> Calcula o perímetro de um retângulo
    quiz ~> Quiz de Ciências!
    mens ~> Mostra a Mensagem incial
    notas ~> Um sitema de notas no osdev
    lr ~> Jogue O Legado dos Reinos via osdev
    upd ~> Verfique a versão do osdev!
    """)

def info():
    ins()
    print(rf"""
    Sistema Criado por: Rada
    Criado em 12/10/26
    Versão: {versao_atual}

    i use osDEV btw
    """)

def mens():
    ins()

def area(valor1, valor2):
    return valor1 * valor2

def perm(valor1, valor2):
    return 2 * (valor1 + valor2)

def area_circ(raio):
    from math import pi

    area = pi * raio ** 2

    return area








def iniciar():
    # A tela de abertura é opcional; o programa continua sem Pillow/Tk.
    try:
        import tkinter as tk
        from tkinter import Image, ImageTk

        splash = tk.Tk()
        splash.overrideredirect(True)
        splash.configure(bg="black")
        imagem = Image.open(Path(__file__).resolve().parent / "OSD.jpg").convert("RGBA")
        foto = ImageTk.PhotoImage(imagem)
        largura, altura = imagem.size
        tela_largura = splash.winfo_screenwidth()
        tela_altura = splash.winfo_screenheight()
        x = (tela_largura - largura) // 2
        y = (tela_altura - altura) // 2
        splash.geometry(f"{largura}x{altura}+{x}+{y}")
        label = tk.Label(splash, image=foto, bd=0)
        label.pack()
        splash.after(2500, splash.destroy)
        splash.mainloop()
    except Exception as e:
        print(f"Tela de abertura indisponível: {e}")


def ler(arquivo):
    with open(arquivo, "r") as arquivo2:
        dentro = arquivo2.read()
        print(arquivo2)

def escrever(arquivo, escrito):
    with open(arquivo, 'w') as arquivo2:
        escrever = arquivo2.write(escrito)



from pathlib import Path

def notas():
    print("Seja bem-vindo ao sistema de notas!")
    tempo(3)
    limpar()

    # Diretório onde as notas serão armazenadas
    BASE_DIR = Path(__file__).resolve().parents[2]
    SAVE_DIR = BASE_DIR / "arks" / "Saves"
    SAVE_DIR.mkdir(parents=True, exist_ok=True)

    while True:
        print("[1] Gravar [2] Ler [3] Excluir [4] Sair")
        print(barra)
        print("\n")

        se = input(seta)

        if se == "1":
            limpar()

            nome_arquivo = input(
                "Qual vai ser o nome do arquivo?: "
            ).strip().lower()

            if not nome_arquivo:
                print("Nome inválido!")
                tempo(2)
                limpar()
                continue

            if not nome_arquivo.endswith(".txt"):
                nome_arquivo += ".txt"

            caminho = SAVE_DIR / nome_arquivo

            print("Criando arquivo...")
            tempo(3)

            print("[Você está escrevendo no arquivo!] Use [Exit] para sair!")
            print(barra)
            p("\n")

            with open(caminho, "w", encoding="utf-8") as arquivo:
                while True:
                    linhaw = input(setaW)

                    if linhaw.lower() == "exit":
                        break

                    arquivo.write(linhaw + "\n")

            print("Texto salvo!")
            tempo(2)
            limpar()

        elif se == "2":
            limpar()

            abrir = input("Digite o nome do arquivo: ").strip().lower()

            if not abrir.endswith(".txt"):
                abrir += ".txt"

            caminho = SAVE_DIR / abrir

            if caminho.exists():
                with open(caminho, "r", encoding="utf-8") as arquivo:
                    conteudo = arquivo.read()

                print(barra)
                p("\n")
                print(conteudo)
                p("\n")
                print(barra)
                time.sleep(5)

            else:
                print("Arquivo não encontrado!")
                tempo(2)

            limpar()

        elif se == "3":
            try:
                nome_arquivo = input("Digite o nome do arquivo a ser excluido: ").lower().strip()
                caminho = SAVE_DIR / (nome_arquivo + ".txt")
                
                os.remove(caminho)
                print("Arquivo removido!")
                tempo(3)
                limpar()
            except FileNotFoundError:
                print("O arquivo não existe!")
                tempo(3)
                limpar()
            except Exception as e:
                print(f"Error ao excluir: {e}")

                
        elif se == "4":
            print("Saindo...")
            tempo(3)
            limpar()
            ins()
            break

        else:
            print("Opção inválida!")
            tempo(2)
            limpar()



def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")




def esperar():
    input("\nPressione ENTER para continuar...")


def escolher(opcoes):
    while True:
        escolha = input("\nEscolha: ")

        if escolha in opcoes:
            return escolha

        print("\nEscolha inválida!")



def digitar(texto, velocidade):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidade)
    print()










def baixar(url, destino):
    destino = Path(destino)

    # Se destino for uma pasta, acrescenta o nome do arquivo da URL
    if destino.is_dir() or not destino.suffix:
        destino.mkdir(parents=True, exist_ok=True)
        nome_arquivo = url.split("/")[-1].split("?")[0]
        destino = destino / nome_arquivo

    requisicao = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(requisicao, timeout=60) as resposta, open(destino, "wb") as f:
        while True:
            bloco = resposta.read(1024 * 64)
            if not bloco:
                break
            f.write(bloco)






















































