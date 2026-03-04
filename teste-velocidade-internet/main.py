#importando a biblioeteca tkinter (já vem instalada no python nativamente)
from tkinter import*
#importando o pillow (serve para manipulação de imagem(Pip install pillow))
from PIL import Image, ImageTk
#importando (pip Install speedtest-cli)
import speedtest
#importando threading (nativo)
import threading

#cores
co0 = "#f0f3f5"  # Preta
co1 = "#121212"  # branca
co2 = "#3fb5a3"  # verde
co3 = "#fc766d"  # vermelha / red
co4 = "#403d3d"   # preta / black
co5 = "#4a88e8"  # Azul / Bblue
co6 = "#228B22"

janela = Tk() #Cria a Janela 
janela.title("teste velocidade")
janela.geometry('420x220')
janela.configure(background=co1)
janela.resizable(width=FALSE, height=FALSE)

# DIVIDINDO A TELA EM DUAS SESSÕES

sessao_logo = Frame(janela, width=420, height=60, bg=co1)
sessao_logo.grid(row=0, column=0, pady=1, padx=0, sticky=NSEW)

sessao_corpo = Frame(janela, width=420, height=160, bg=co1)
sessao_corpo.grid(row=1, column=0, pady=1, padx=0, sticky=NSEW)

#configurando as sessões(aqui adiciona a imagem ao nosso container)

imagem = Image.open('assets/speed.png')
imagem = imagem.resize((55,55))
imagem = ImageTk.PhotoImage(imagem)


l_logo_imagem = Label(sessao_logo, height=60, image=imagem, compound=LEFT, padx=10, anchor='nw', font=('Ivy 16 bold'), bg=co1, fg=co3)
l_logo_imagem.place(x=20, y=0)


l_logo_nome = Label(sessao_logo, text='Teste de Velocidade', padx=10, anchor=NE, font=('Ivy 20'), bg=co1, fg=co6)
l_logo_nome.place(x=75, y=10)

l_logo_linha = Label(sessao_logo, width=420, anchor=NW, font=('Ivy 1'), bg=co2)
l_logo_linha.place(x=0, y=57)

def testar_velocidade():
    speed = speedtest.Speedtest()
    speed.get_best_server()

    download = speed.download() / 1_000_000
    upload = speed.upload() / 1_000_000

    janela.after(0, atualizar_interface, download, upload)
    
def atualizar_interface(download, upload):
    l_download['text'] = f"{download:.2f}"
    l_upload['text'] = f"{upload:.2f}"

    botao_testar['text'] = 'Teste novamente'

def iniciar_teste():
    botao_testar['text'] = 'testando...'
    threading.Thread(target=testar_velocidade).start()





#AQUI SERÁ A CONFIGURAÇÃO DO CORPO - parte esquerda


l_download = Label(sessao_corpo, text='', anchor=NW, font=('arial 28'), bg=co1, fg=co0)
l_download.place(relx=0.22, y=40, anchor='center')
l_download_mb = Label(sessao_corpo, text='Mbps download', anchor=NW, font=('Ivy 10'), bg=co1, fg=co6)
l_download_mb.place(x=40, y=70)
imagem_down = Image.open('assets/down.png')
imagem_down = imagem_down.resize((50,50))
imagem_down = ImageTk.PhotoImage(imagem_down)
l_logo_imagem = Label(sessao_corpo, height=60, image=imagem_down, compound=LEFT, padx=10, anchor='nw', font=('Ivy 16 bold'), bg=co1, fg=co3)
l_logo_imagem.place(x=160, y=35)



#AQUI SERÁ A CONFIGURAÇÃO DO CORPO - parte direita

l_upload = Label(sessao_corpo, text='', anchor=NW, font=('arial 28'), bg=co1, fg=co0)
l_upload.place(relx=0.78, y=40, anchor='center')
l_upload_mb = Label(sessao_corpo, text='Mbps upload', anchor=NW, font=('Ivy 10'), bg=co1, fg=co6)
l_upload_mb.place(x=290, y=70)
imagem_up = Image.open('assets/up.png')
imagem_up = imagem_up.resize((50,50))
imagem_up = ImageTk.PhotoImage(imagem_up)
l_logo_imagem = Label(sessao_corpo, height=60, image=imagem_up, compound=LEFT, padx=10, anchor='nw', font=('Ivy 16 bold'), bg=co1, fg=co3)
l_logo_imagem.place(x=200, y=35)



botao_testar = Button(sessao_corpo, command=iniciar_teste, text='Iniciar teste', font=('Ivy 10 bold'), relief=RAISED, overrelief=RIDGE, bg=co6, fg=co0)
botao_testar.place(x=150, y=120)



janela.mainloop ()
