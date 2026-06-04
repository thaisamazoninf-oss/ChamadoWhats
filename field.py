import pyautogui
import pyperclip
import pandas as pd
import time
import os

assuntos = {
    "sem": {
        "titulo": "Chamado sem anexo",
        "conteudo": "Verificar por gentileza",
        },
    "anexo": {
        "titulo": "Chamado com anexo",
        "conteudo": "Verificar por gentileza",
        },
    
}

#------------ Mostra assunto --------------------------#
print("\nAssuntos disponiveis:")
for chave, info in assuntos.items():
    print(f"- {chave}: {info['titulo']}")

entrada_assunto = input("Digite o assunto exatamente como mostrado acima: ").strip().lower()
if entrada_assunto not in assuntos:
    print("Assunto inválido.")
    exit()
    
#--------------- Concatenação -----------------------------------#    
conteudo = assuntos[entrada_assunto]["conteudo"]

texto = f"{conteudo}"
#--------------------- Ações ----------------------------------#
df = pd.read_csv('dados.csv')
df.columns = df.columns.str.strip()
df['Equipe'] = df['Equipe'].ffill()

if entrada_assunto == "sem":
    #Copiar Edificio
    print("\nCopiando Edificil")
    time.sleep(2)
    pyautogui.click(x=799, y=470)
else: 
    #Copiar Edificio
    print("\nCopiando Edificil")
    time.sleep(2)
    pyautogui.click(x=807, y=488)
    
pyautogui.hotkey("ctrl", "a")
pyautogui.hotkey("ctrl", "c")
time.sleep(0.5)

cidade = pyperclip.paste().strip()
    
resultado = df[df['Cidade'].str.strip().str.lower() == cidade.lower()]

if not resultado.empty:
    equipe = resultado.iloc[0]['Equipe']
    
    pyperclip.copy(equipe)
    time.sleep(0.5)
    print("\nClique em ações")
    time.sleep(2)
    pyautogui.click(x=1214, y=222)
    
    print("\nClique em atribuir")
    time.sleep(2)
    pyautogui.click(x=1232, y=314)
    time.sleep(5)
    pyautogui.hotkey('ctrl','v')
    
    print("\nClique em OK")
    time.sleep(2)
    pyautogui.click( x=1030, y=805)
    
    print("\nClique em Descrição")
    time.sleep(2)
    pyautogui.click( x=312, y=489)
    
    # Adicionando Descrição. 
    print("\nAdicionando descrição")
    pyperclip.copy(texto)
    pyautogui.hotkey("ctrl", "v")
else:
    print('Cidade não encontrada.')

