import pyautogui
import pyperclip
import time

def preencher_assyst(tipo, nome, oab, estado, cpf, email, matricula, assunto_titulo, modo_titulo, maquina_titulo, tipos, assuntos, modos, maquinas, tombo, contato):
    if tipo == "":
        print("Erro: perfil não selecionado.")
        return

    if tipo == "S":
        usuario_formatado = matricula.strip()
    elif tipo == "AE":
        usuario_formatado = f"{nome.strip().upper()} OAB {estado.strip().upper()} nº:{oab.strip()} - D"
    elif tipo == "E":
        usuario_formatado = f"{nome.strip().upper()} CPF - {cpf.strip()}"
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
    entrada_maquina = [k for k,v in maquinas.items() if v['tituloMaquina'] == maquina_titulo][0]
    #modo = modos[entrada_modo]
    #maquina = maquinas[entrada_maquina]
    if tipo != "S":
        modo_titulo = ""
        maquina_titulo = ""
        #modo = {"tituloModo": ""}
        #maquina = {"tituloMaquina": ""}
    conteudo = assunto['conteudo']
    resumo = assunto['resumo']
    categoria = assunto['categoria']
    perfil = tipos[tipo]['perfil']

#------------------- Número de contato ----------------------#
    if tipo in ["A", "AE", "S", "E"]:
        print("\nNúmero de contato")
        microsip = f"{contato}"
    else:
        microsip = "N/A"

    # Advogados e externos.
    texto = f"{perfil}{nome.strip().title()},{conteudo}\n" if tipo == "E" else f"{perfil}{conteudo}" 

    item = f"{assuntos[entrada_assunto]['item']}"


    if tipo in ["A", "E", "AE"]:
        print("\nClicando no campo usuário")
        pyautogui.rightClick(x=364, y=356)
        time.sleep(3)
        pyautogui.click(x=436, y=398)
        print("\nAdicionando informação em 5 segundos")
        time.sleep(5)
        pyautogui.click(x=810, y=505)
        pyperclip.copy(usuario_formatado)
        pyautogui.hotkey("ctrl", "v")

        print("\nClique em ok")
        time.sleep(5)
        pyautogui.click(x=974, y=553)
        time.sleep(0.5)
        pyautogui.press("tab")
        print("\nAdicinando telefone")
        pyperclip.copy(microsip)
        pyautogui.hotkey("ctrl", "v")

    else:
        print("\nClicando no campo usuário")
        time.sleep(3)
        pyautogui.click(x=360, y=354)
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
        time.sleep(0.2)
        pyautogui.press("tab")
        print("\nCopiando Sala")
        time.sleep(2)
        pyautogui.hotkey("ctrl", "a")
        pyautogui.hotkey("ctrl", "c")
        time.sleep(0.5)
        sala = pyperclip.paste().strip()

        
        #Servidor + Presencial + computador corporativo
        text2 = f"{maquina_titulo}\nTombo: {tombo}\n\n{modo_titulo}\nLocal: {edificio} - {sala}\n\nContato: {microsip}\nRamal:XXXX."
        #Servidor + Presencial + computador pessoal
        text3 = f"{maquina_titulo}\n\n{modo_titulo}\nLocal: {edificio} - {sala}\n\nContato: {microsip}\nRamal:XXXX."
        #Servidor + Teletrabalho + computador pessoal   
        text4 = f"{maquina_titulo}\n\n{modo_titulo}\n\nContato: {microsip}"
        #Servidor + Teletrabalho + computador corporativo   
        text5 = f"{maquina_titulo}\nTombo: {tombo}\n\n{modo_titulo}\n\nContato: {microsip}"
        time.sleep(3)
        #--------- Adicionando contato no Assyst -----------#
        pyautogui.click(x=903, y=349)
        print("\nAdicinando telefone")
        pyperclip.copy(microsip)
        pyautogui.write('/')
        pyautogui.hotkey("ctrl", "v")

    if tipo in ["A", "AE"]:
        print("\nClicando no campo seção")
        time.sleep(3)
        pyautogui.click(x=295, y=465)
        print("\nAdicionando nome advogado")
        time.sleep(2)
        pyautogui.write('Advogado')
        print("\nClique confirmando advogado")
        time.sleep(3)
        pyautogui.click(x=228, y=488)
    elif tipo == "E":
        print("\nClicando no campo seção")
        time.sleep(3)
        pyautogui.click(x=295, y=465)
        print("\nAdicionando no Jurisdicionado")
        time.sleep(2)
        pyautogui.write('Juris')
        print("\nAdicionando no Jurisdicionado")
        time.sleep(3)
        pyautogui.click(x=268, y=490)

    tabs = 4 if tipo in ["A", "AE", "E"] else 7
    for _ in range(tabs):
        pyautogui.press("tab")
        time.sleep(0.1)

    print("\nAdicionando resumo")
    pyperclip.copy(resumo)
    pyautogui.hotkey("ctrl", "v")

    time.sleep(0.2)
    pyautogui.press("tab")

    if entrada_assunto in ["5", "6","9","10","11","15","16","17","18","19","21","22","25","27","29"]:
        if tipo in ["A", "AE", "E", "Q"]:
            print("\nAdicionando descrição")
            pyperclip.copy(texto)
            pyautogui.hotkey("ctrl", "v")
        #Servidor + Presencial + computador corporativo
        elif tipo == "S" and modo_titulo == "Servidor(a) está presencial." and maquina_titulo == "Máquina Corporativa.":
            print("\nAdicionando descrição")
            pyperclip.copy(texto)
            pyautogui.hotkey("ctrl", "v")
            pyperclip.copy(text2)
            pyautogui.hotkey("ctrl", "v")
            
        #Servidor + Presencial + computador pessoal
        elif tipo == "S" and modo_titulo == "Servidor(a) está presencial." and maquina_titulo == "Máquina Pessoal.":
            print("\nAdicionando descrição")
            pyperclip.copy(texto)
            pyautogui.hotkey("ctrl", "v")
            pyperclip.copy(text3)
            pyautogui.hotkey("ctrl", "v")
        
        #Servidor + Teletrabalho + computador pessoal    
        elif tipo == "S"and modo_titulo == "Servidor(a) está em teletrabalho." and maquina_titulo == "Máquina Pessoal.":
            print("\nAdicionando descrição")
            pyperclip.copy(texto)
            pyautogui.hotkey("ctrl", "v")
            pyperclip.copy(text4)
            pyautogui.hotkey("ctrl", "v")
            
        #Servidor + Teletrabalho + computador corporativo    
        elif tipo == "S"and modo_titulo == "Servidor(a) está em teletrabalho." and maquina_titulo == "Máquina Corporativa.":
            print("\nAdicionando descrição")
            pyperclip.copy(texto)
            pyautogui.hotkey("ctrl", "v")
            pyperclip.copy(text5)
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
    pyautogui.click(x=861, y=795)
    time.sleep(4)
    
#-------------Tombo-------------------# 

    # 2x TAb 
    for _ in range(2):
        pyautogui.press("tab")
        time.sleep(0.2)
        
    #Colar Item
    print("\nAdicionando tombo")
    pyperclip.copy(tombo)
    pyautogui.hotkey("ctrl", "v")
            
    #clica em "opção de tombo"
    print("\nclica no tombo")
    time.sleep(2)
    pyautogui.click(x=725, y=798)
    time.sleep(4)

#-------------------Preenchimento Categoria --------------------------#

    pyautogui.pres("tab")
    time.sleep(0.1)

    print("\nAdicionando categoria")
    pyperclip.copy(categoria)
    pyautogui.hotkey("ctrl", "v")
    print("\nclica na categoria")
    time.sleep(4)
    pyautogui.click(x=360, y=628)

    if tipo in ["A", "E", "AE"]:
        print("\nPreenchendo e-mail/OAB/CPF")
        time.sleep(4)
        pyautogui.click(x=950, y=787)
        pyperclip.copy(email.strip())
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.5)
        pyautogui.press("tab")
        pyautogui.click(x=220, y=617)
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
