import pyautogui
import pandas as pd
import time

# configuração do tempo de espera entre comandos do pyautogui
pyautogui.PAUSE = 0.5

link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'

# abrir o sistema
pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')
pyautogui.write(link)
pyautogui.press('enter')

