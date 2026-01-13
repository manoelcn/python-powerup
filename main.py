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
