import pyautogui
import pandas as pd
from dotenv import load_dotenv
import time
import os

load_dotenv()

# configuração do tempo de espera entre comandos do pyautogui
pyautogui.PAUSE = 0.5

link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'

# importar base de dados
table = pd.read_csv('produtos.csv')

# abrir o sistema
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')
pyautogui.write(link)
pyautogui.press('enter')

# tempo para o site carregar
time.sleep(3)

# fazer o login no sistema
pyautogui.click(x=674, y=517) # posição do campo email
pyautogui.write(os.getenv('EMAIL'))
pyautogui.press('tab')
pyautogui.write(os.getenv('PASSWORD'))
pyautogui.press('tab')
pyautogui.press('enter')

# tempo para o site carregar
time.sleep(3)

# cadastrar produtos
for line in table.index:
    codigo = str(table.loc[line, 'codigo'])
    marca = str(table.loc[line, 'marca'])
    tipo = str(table.loc[line, 'tipo'])
    categoria = str(table.loc[line, 'categoria'])
    preco_unitario = str(table.loc[line, 'preco_unitario'])
    custo = str(table.loc[line, 'custo'])
    obs = str(table.loc[line, 'obs'])
    pyautogui.click(x=705, y=368) # posição do primeiro campo do formulário

    # preenche informações do formulário
    pyautogui.write(codigo)
    pyautogui.press('tab')
    pyautogui.write(marca)
    pyautogui.press('tab')
    pyautogui.write(tipo)
    pyautogui.press('tab')
    pyautogui.write(categoria)
    pyautogui.press('tab')
    pyautogui.write(preco_unitario)
    pyautogui.press('tab')
    pyautogui.write(custo)
    pyautogui.press('tab')

    # verifica se o campo obs é nulo
    if obs != 'nan': 
        pyautogui.write(obs)

    pyautogui.press('tab')
    pyautogui.press('enter')

    # volta para o início da tela
    pyautogui.scroll(1000)
