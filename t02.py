import pyautogui
import pyperclip
import time

def preencher_assyst(tipo, nome, oab, estado, cpf, email, matricula, assunto_titulo, modo_titulo, tipos, assuntos, modos):
    if tipo == "":
        print("Erro: perfil não selecionado.")
        return

    if tipo == "S":
        usuario_formatado = matricula.strip()
    elif tipo == "AE":
        usuario_formatado = f"{nome.strip().upper()} OAB {estado.strip().upper()} nº:{oab.strip()} - D"
    elif tipo == "E":
        usuario_formatado = f"{nome.strip().upper()} CPF-{cpf.strip()}"
    elif tipo == "Q":
        usuario_formatado = "USUARIO NAO REGISTRADO(Usuário Não Registrado)"
    elif tipo == "A":
        usuario_formatado = f"OAB:{oab.strip()}"

    if tipo == "A":
        try:
            print("\nSelecione as informações OAB")
            time.sleep(5)
            pyautogui.hotkey("ctrl", "c")
            time.sleep(0.5)
            infoOAB = pyperclip.paste().strip()
            usuario_formatado = infoOAB
        except:
            usuario_formatado = "Erro ao copiar OAB"

    entrada_assunto = [k for k,v in assuntos.items() if v['titulo'] == assunto_titulo][0]
    assunto = assuntos[entrada_assunto]
    entrada_modo = [k for k,v in modos.items() if v['tituloModo'] == modo_titulo][0]
    modo = modos[entrada_modo]
    if tipo != "S":
        modo_titulo = ""
        modo = {"tituloModo": ""}
    conteudo = assunto['conteudo']
    resumo = assunto['resumo']
    categoria = assunto['categoria']
    perfil = tipos[tipo]['perfil']

    if tipo in ["A", "AE", "S", "E"]:
        print("\nCopiando número do MicroSIP")
        time.sleep(2)
        pyautogui.click(x=-276, y=-860)
        pyautogui.hotkey("ctrl", "a")
        pyautogui.hotkey("ctrl", "c")
        time.sleep(0.5)
        microsip = pyperclip.paste().strip()
    else:
        microsip = "N/A"

    texto = f"{perfil}{nome.strip().title()},{conteudo}\n" if tipo == "E" else f"{perfil}{conteudo}"
    
    item = f"{assuntos[entrada_assunto]['item']}"

#-------------Acessando Assyst--------------------------#

    if entrada_assunto in ["5", "7", "8","10","12","14"]:
        print("\nAbrindo página Requisição")
        time.sleep(2)
        pyautogui.click(x=444, y=20)
    else:
        print("\nAbrindo página Incidente")
        time.sleep(2)
        pyautogui.click(x=289, y=16)

    if tipo in ["A", "E", "AE"]:
        print("\nClicando no campo usuário")
        pyautogui.rightClick(x=374, y=318)
        time.sleep(3)
        pyautogui.click(x=484, y=364)
        print("\nAdicionando informação em 5 segundos")
        time.sleep(5)
        pyautogui.click(x=823, y=488)
        pyperclip.copy(usuario_formatado)
        pyautogui.hotkey("ctrl", "v")
        print("\nClique em ok")
        time.sleep(5)
        pyautogui.click(x=883, y=536)
        
        #----------- adicionando telefone ---------------#
        time.sleep(0.5)
        pyautogui.press("tab")
        print("\nAdicinando telefone")
        pyperclip.copy(microsip)
        pyautogui.hotkey("ctrl", "v")
    else:
        print("\nClicando no campo usuário")
        time.sleep(3)
        pyautogui.click(x=374, y=318)
        pyperclip.copy(usuario_formatado)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.9)
        pyautogui.press("tab")

    if tipo == "S":
        for _ in range(5):
            pyautogui.press("tab")
            time.sleep(0.1)
        print("\nCopiando Edificio")
        time.sleep(2)
        pyautogui.hotkey("ctrl", "a")
        pyautogui.hotkey("ctrl", "c")
        time.sleep(0.5)
        edificio = pyperclip.paste().strip()
        #------------- Copiando Sala -------------#
        time.sleep(0.2)
        pyautogui.press("tab")
        print("\nCopiando Sala")
        time.sleep(2)
        pyautogui.hotkey("ctrl", "a")
        pyautogui.hotkey("ctrl", "c")
        time.sleep(0.5)
        sala = pyperclip.paste().strip()
        text2 = f"{modo_titulo}\nLocal: {edificio} - {sala}\nContato: {microsip}"
        time.sleep(3)
        pyautogui.click(x=802, y=318)
        print("\nAdicinando telefone")
        pyperclip.copy(microsip)
        pyautogui.write('/')
        pyautogui.hotkey("ctrl", "v")

    if tipo in ["A", "AE"]:
        print("\nClicando no campo seção")
        time.sleep(3)
        pyautogui.click(x=230, y=427)
        print("\nAdicionando nome advogado")
        time.sleep(2)
        pyautogui.write('Advogado')
        print("\nClique confirmando advogado")
        time.sleep(3)
        pyautogui.click(x=205, y=463)
    elif tipo == "E":
        print("\nClicando no campo seção")
        time.sleep(3)
        pyautogui.click(x=230, y=427)
        print("\nAdicionando no Jurisdicionado")
        time.sleep(2)
        pyautogui.write('Juris')
        print("\nAdicionando no Jurisdicionado")
        time.sleep(3)
        pyautogui.click(x=205, y=463)

    tabs = 4 if tipo in ["A", "AE", "E"] else 7
    for _ in range(tabs):
        pyautogui.press("tab")
        time.sleep(0.1)

    #----------- Resumo ----------------#
    print("\nAdicionando resumo")
    pyperclip.copy(resumo)
    pyautogui.hotkey("ctrl", "v")

    time.sleep(0.2)
    pyautogui.press("tab")

    if entrada_assunto in ["5", "6","9","10","11","15","16"]:
        if tipo in ["A", "AE", "E", "Q"]:
            print("\nAdicionando descrição")
            pyperclip.copy(texto)
            pyautogui.hotkey("ctrl", "v")
        else:
            print("\nAdicionando descrição")
            pyperclip.copy(texto)
            pyautogui.hotkey("ctrl", "v")
            pyperclip.copy(text2)
            pyautogui.hotkey("ctrl", "v")
    else:
        print("\nAdicionando descrição")
        pyperclip.copy(texto)
        pyautogui.hotkey("ctrl", "v")
    
    #-------------item-------------------# 
    # 2x TAb 
    for _ in range(2):
        pyautogui.press("tab")
        time.sleep(0.2)

    #Colar Item
    print("\nAdicionando item")
    pyperclip.copy(item)
    pyautogui.hotkey("ctrl", "v")
            
    #clica em "opção de item"
    print("\nclica no item")
    time.sleep(2)
    pyautogui.click(x=771, y=789)
    time.sleep(4)
    

 #-------------------Preenchimento Categoria --------------------------#

    for _ in range(3):
        pyautogui.press("tab")
        time.sleep(0.1)

    print("\nAdicionando categoria")
    pyperclip.copy(categoria)
    pyautogui.hotkey("ctrl", "v")
    print("\nclica na categoria")
    time.sleep(4)
    pyautogui.click(x=227, y=629)

    if tipo in ["A", "E", "AE"]:
        print("\nPreenchendo e-mail/OAB/CPF")
        time.sleep(4)
        pyautogui.click(x=937, y=715)
        pyperclip.copy(email.strip())
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.5)
        pyautogui.press("tab")
        pyautogui.click(x=234, y=834)
        time.sleep(1.5)

        pyautogui.press("tab")
        pyperclip.copy(cpf.strip())
        pyautogui.hotkey("ctrl", "v")

        if tipo == "E":
            time.sleep(2)
            pyautogui.moveTo(x=1267, y=598, duration=0.5)
            pyautogui.scroll(950)
            print("concluido com sucesso!")

    if tipo in ["A", "AE"]:
        time.sleep(0.5)
        pyautogui.press("tab")
        pyperclip.copy(oab.strip())
        pyautogui.hotkey("ctrl", "v")
        time.sleep(2)
        pyautogui.moveTo(x=1267, y=598, duration=0.5)
        pyautogui.scroll(950)
        print("concluido com sucesso!")
    else:
        time.sleep(2)
        pyautogui.moveTo(x=1267, y=598, duration=0.5)
        pyautogui.scroll(950)

    print("\nPerfil:", perfil)
    print("Nome:", nome)
    if tipo in ["A", "AE"]:
        print("OAB:", oab)
        print("CPF:", cpf)
        print("E-mail:", email)
    elif tipo == "S":
        print("Matricula:", matricula)
    print("Assunto:", entrada_assunto, ":", resumo)
    print("concluido com sucesso!")
