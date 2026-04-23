import matplotlib.pyplot as plt

def consulta8(df):
    #Filtra solo los pasajeros de primera clase
    res = df.query("Pclass == 1")

    #Crea la figura del grafico
    fig = plt.figure(figsize=(8, 5))
    
    #Obtiene las edades de primera clase eliminando nulos
    edades = res["Age"].dropna()
    
    #Histograma de edades para pasajeros de primera clase
    edades.hist(bins=15, color='gold', edgecolor='black', alpha=0.7)
    
    #Etiquetas de los ejes
    plt.xlabel('Edad (años)')
    plt.ylabel('Cantidad de pasajeros')
    plt.title('Distribucion de edades - Pasajeros de primera clase', fontweight='bold')
    
    #Añade cuadricula
    plt.grid(True, alpha=0.3, linestyle=':')
    plt.tight_layout()

    return str(res.head(419)), fig