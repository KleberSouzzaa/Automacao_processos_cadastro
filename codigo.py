#bibliotecas= pacotes de código
#pip install pyautogui ou python -m pip install pyautogui



import pyautogui #importa a biblioteca pyautogui  #biblioteca para automação de mouse e teclado
import time #biblioteca para trabalhar com tempo e pausas

# pyautogui.click -> clica
# pyautogui.write -> escreve um texto
# pyautogui.press -> pressiona uma tecla
# pyautogui.hotkey -> pressiona uma combinação de teclas (um atalho)

pyautogui.PAUSE = 0.5 #coloca uma pausa de 0.5 segundo entre cada comando do pyautogui
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" #link do sistema da empresa
# Passo a passo do código para cadastrar produtos em um sistema
# passo 1: entrar no sistema da empresa
#abriria o navegador 
pyautogui.press("win") #pressiona a tecla windows
pyautogui.write("chrome") #escreve chrome
pyautogui.press("enter") #pressiona enter

pyautogui.write(link) #escreve o link do sistema
pyautogui.press("enter") #pressiona enter
# fazer uma pausa maior para o site carregar
time.sleep(1) #pausa de 2 segundos para o site carregar

# passo 2: fazer login com usuario e senha
#clicar no campo de email
pyautogui.click(x=397, y=411) #clicar no campo de email
pyautogui.write("klebersouza@gmail.com") #escrever o email
pyautogui.press("tab") #pressionar a tecla tab para ir para o campo de senha
pyautogui.write("vivalavida") #escrever a senha
pyautogui.press("tab") #pressionar a tecla tab para ir para o botão entrar
pyautogui.press("enter") #pressionar enter para fazer login
time.sleep(2) #pausa de 2 segundos para o sistema carregar

# passo 3: abrir a base de dados (importar o arquivo) 
# pip install pandas openpyxl #bibliotecas para trabalhar com excel e dataframes
import pandas

tabela = pandas.read_csv("produtos.csv") #ler a tabela de produtos
print(tabela) #mostrar a tabela de produtos

for linha in tabela.index:
    # passo 4: cadastrar 1 produto novo
    pyautogui.click(x=391, y=300) #clicar no botão novo produto
   
    #código do produto
    codigo = str(tabela.loc[linha,"codigo"]) #pegar a linha atual da tabela
    pyautogui.write(codigo) 
    pyautogui.press("tab")
    #marca
    marca = str(tabela.loc[linha,"marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    #tipo
    tipo = str(tabela.loc[linha,"tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    #categoria
    categoria = str(tabela.loc[linha,"categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    #preço
    preco = str(tabela.loc[linha,"preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    #custo
    custo = str(tabela.loc[linha,"custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    #observação
    obs = str(tabela.loc[linha,"obs"])
    if obs == "nan":
        obs = "-"
    pyautogui.write(obs)
    pyautogui.press("tab") # passar para o botão enviar

    pyautogui.press("enter") #clicar no botão enviar
    #voltar no inicio da tela
    pyautogui.scroll(5000) #rolar a tela para cima

# passo 5: repitir o passo 3 até acabar a lista de produtos