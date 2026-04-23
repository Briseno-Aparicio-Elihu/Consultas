def validar_login(username, password):
    #Intenta abrir el archivo de usuarios y contraseñas
    try:
        #Abre el archivo en modo lectura
        with open("users.txt", "r") as file:
            #Recorre cada linea del archivo
            for line in file:
                #Separa usuario y contraseña usando la coma como separador
                user, pwd = line.strip().split(",")
                #Verifica si coinciden con los ingresados
                if username == user and password == pwd:
                    return True  # Credenciales correctas
    except:
        #Si el archivo no existe o hay error de lectura, retorna False
        return False
    return False  #Recorrio todo el archivo sin encontrar coincidencia