import matplotlib.pyplot as plt

def consulta9(df):
    #Cuenta cuantos pasajeros embarcaron en cada puerto (C = Cherburgo, Q = Queenstown, S = Southampton)
    data = df["Embarked"].value_counts().dropna()

    #Crea la figura del grafico
    fig = plt.figure(figsize=(7, 5))
    
    #Grafico de barras
    data.plot(kind="bar", color='mediumpurple', edgecolor='black')
    
    #Etiquetas de los ejes
    plt.xlabel('Puerto de embarque')
    plt.ylabel('Cantidad de pasajeros')
    plt.title('Distribucion de pasajeros por puerto de embarque', fontweight='bold')
    
    #Muestra los valores exactos sobre cada barra
    for i, v in enumerate(data):
        plt.text(i, v + 5, str(v), ha='center', fontweight='bold')
    
    #Renombra las etiquetas del eje X con los nombres completos
    plt.xticks([0, 1, 2], ['Cherburgo (C)', 'Queenstown (Q)', 'Southampton (S)'], rotation=0)
    
    #Añade cuadricula en el eje Y
    plt.grid(True, axis='y', alpha=0.3, linestyle=':')
    plt.tight_layout()

    #Retorna los datos y la figura
    return str(data), fig