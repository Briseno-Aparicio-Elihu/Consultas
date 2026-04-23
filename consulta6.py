import matplotlib.pyplot as plt

def consulta6(df):
    #Cuenta cuantos sobrevivieron (1) y cuantos murieron (0)
    data = df["Survived"].value_counts()

    #Crea la figura del grafico
    fig = plt.figure(figsize=(7, 5))
    
    #Grafico de torta
    colores = ['#2ecc71', '#e74c3c']
    explode = (0.05, 0)
    
    data.plot(kind="pie", autopct="%1.1f%%", colors=colores, explode=explode, startangle=90)
    
    plt.title('Porcentaje de supervivencia en el Titanic', fontweight='bold', pad=20)
    
    #Renombra las etiquetas de la leyenda
    plt.legend(['Sobrevivieron', 'No sobrevivieron'], loc='upper right')
    
    #Asegura que el circulo sea perfecto
    plt.axis('equal')
    plt.tight_layout()

    #Retorna los datos y la figura
    return str(data), fig