import matplotlib.pyplot as plt

def consulta2(df):
    #Obtiene estadisticas descriptivas de todo el dataframe
    texto = str(df.describe())

    #Crea figura
    fig = plt.figure(figsize=(8, 5))
    
    #Limpia datos nulos de la columna Fare (tarifa)
    tarifas = df["Fare"].dropna()
    
    #Histograma
    tarifas.hist(bins=30, color='seagreen', edgecolor='black', alpha=0.7)
    
    plt.xlabel('Tarifa (dolares)')
    plt.ylabel('Cantidad de pasajeros')
    plt.title('Distribucion de tarifas del Titanic', fontweight='bold')
    
    #Añade cuadricula y leyenda
    plt.grid(True, alpha=0.3, linestyle=':')
    plt.legend()
    plt.tight_layout()

    return texto, fig