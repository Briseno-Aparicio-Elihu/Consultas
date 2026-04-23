import matplotlib.pyplot as plt

def consulta4(df):
    #Filtra los pasajeros mayores de 30 años
    res = df.query("Age > 30")

    #Crea la figura del grafico
    fig = plt.figure(figsize=(8, 5))
    
    #Obtiene las tarifas del grupo filtrado, eliminando nulos
    tarifas = res["Fare"].dropna()
    
    #Histograma de tarifas para mayores de 30 años
    tarifas.hist(bins=25, color='teal', edgecolor='black', alpha=0.7)
    
    #Etiquetas de los ejes
    plt.xlabel('Tarifa (dolares)')
    plt.ylabel('Cantidad de pasajeros')
    plt.title('Distribucion de tarifas - Pasajeros mayores de 30 años', fontweight='bold')
    
    #Añade cuadricula
    plt.grid(True, alpha=0.3, linestyle=':')
    plt.tight_layout()

    return str(res.head(419)), fig