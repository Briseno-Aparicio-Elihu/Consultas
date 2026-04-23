import matplotlib.pyplot as plt

def consulta1(df):
    #Obtiene texto con las primeras 10 filas
    texto = str(df.head(419))

    fig = plt.figure(figsize=(8, 5))
    
    #Limpia datos nulos y genera histograma mejorado
    edades = df["Age"].dropna()
    edades.hist(bins=20, color='steelblue', edgecolor='black', alpha=0.7)
    
    plt.xlabel('Edad (años)')
    plt.ylabel('Cantidad de pasajeros')
    plt.title('Distribucion de edades en el Titanic', fontweight='bold')
    
    #Añade cuadricula y leyenda
    plt.grid(True, alpha=0.3, linestyle=':')
    plt.legend()
    plt.tight_layout()

    return texto, fig