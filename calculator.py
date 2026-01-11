# CALCULADORA EM PYTHON | TKINTER
# Projeto desenvolvido para estudo e portfólio
# HOLANDAZ 𓄀

from tkinter import *

# CORES 
cor1 = "#0c011c"    # tela
cor2 = "#252329"    # botões
cor3 = "#FF7300"    # operadores
cor4 = "#ffffff"    # texto
sombra = "#1a1820"  # sombra fake

# JANELA 
janela = Tk()
janela.title("𝑪𝒂𝒍𝒄𝒖𝒍𝒂𝒅𝒐𝒓𝒂")
janela.geometry("220x295")
janela.resizable(False, False)
janela.configure(bg=cor2)

# FRAMES 
frame_tela = Frame(janela, width=230, height=60, bg=cor1)
frame_tela.grid(row=0, column=0)

frame_estrutura = Frame(janela, width=230, height=255, bg=cor2)
frame_estrutura.grid(row=1, column=0)

# VARIÁVEIS 
expressao = ""

# FUNÇÕES 

def inserir(valor):
    global expressao

    operadores = "+-*/%."
    valor = str(valor)  

    if not expressao and valor in operadores:
        return

    if expressao and valor in operadores and expressao[-1] in operadores:
        return

    expressao += valor
    valor_text.set(expressao)

def limpar():
    global expressao
    expressao = ""
    valor_text.set("")


def apagar():
    global expressao
    expressao = expressao[:-1]
    valor_text.set(expressao)

def calcular():
    global expressao
    try:
        resultado = str(eval(expressao))
        valor_text.set(resultado)
        expressao = resultado
    except:
        valor_text.set("Erro")
        expressao = ""

# TECLADO 
def teclado(event):
    if event.char in "0123456789+-*/.":
        inserir(event.char)
    elif event.keysym == "Return":
        calcular()
    elif event.keysym == "BackSpace":
        apagar()
    elif event.keysym == "Escape":
        limpar()

janela.bind("<Key>", teclado)

# TELA 
valor_text = StringVar()
Label(
    frame_tela,
    textvariable=valor_text,
    width=15,
    height=2,
    padx=5,
    anchor="e",
    justify=RIGHT,
    font=("Helvetica", 17, "italic"),
    bg=cor1,
    fg=cor4
).place(x=0, y=0)

# BOTÕES 
def botao(texto, x, y, comando, cor=cor2, largura=5):
    Frame(
        frame_estrutura,
        bg=sombra,
        width=largura * 20,
        height=40
    ).place(x=x+1, y=y+1)

    btn = Button(
        frame_estrutura,
        text=texto,
        width=largura,
        height=2,
        bg=cor,
        fg=cor4,
        font=('Helvetica', 11, 'italic bold'),
        relief=RIDGE,
        bd=1,
        command=comando
    )
    btn.place(x=x, y=y)

    btn.bind("<ButtonPress-1>", lambda e: btn.place(x=x+1, y=y+1))
    btn.bind("<ButtonRelease-1>", lambda e: btn.place(x=x, y=y))

# LAYOUT 
botao("C", 0, 0, limpar, largura=11)
botao("%", 110, 0, lambda: inserir("%"))
botao("/", 165, 0, lambda: inserir("/"), cor3)

botao("7", 0, 47, lambda: inserir(7))
botao("8", 55, 47, lambda: inserir(8))
botao("9", 110, 47, lambda: inserir(9))
botao("*", 165, 47, lambda: inserir("*"), cor3)

botao("4", 0, 94, lambda: inserir(4))
botao("5", 55, 94, lambda: inserir(5))
botao("6", 110, 94, lambda: inserir(6))
botao("-", 165, 94, lambda: inserir("-"), cor3)

botao("1", 0, 141, lambda: inserir(1))
botao("2", 55, 141, lambda: inserir(2))
botao("3", 110, 141, lambda: inserir(3))
botao("+", 165, 141, lambda: inserir("+"), cor3)

botao("0", 0, 188, lambda: inserir(0), largura=11)
botao(".", 110, 188, lambda: inserir("."))
botao("=", 165, 188, calcular, cor3)

janela.mainloop()

# HOLANDAZ 𓄀
