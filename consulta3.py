import matplotlib.pyplot as plt

def consulta3(df):
    #Cuenta cuantos hombres y mujeres hay en el dataset
    data = df["Sex"].value_counts()

    #Crea la figura del grafico
    fig = plt.figure(figsize=(7, 5))
    
    data.plot(kind="bar", color=['steelblue', 'coral'], edgecolor='black')
    
    #Etiquetas de los ejes
    plt.xlabel('Sexo')
    plt.ylabel('Cantidad de pasajeros')
    plt.title('Distribucion de hombres y mujeres en el Titanic', fontweight='bold')
    
    #Muestra los valores exactos sobre cada barra
    for i, v in enumerate(data):
        plt.text(i, v + 5, str(v), ha='center', fontweight='bold')
    
    #Rotula las etiquetas del eje X para mejor lectura
    plt.xticks(rotation=0)
    
    #Añade cuadricula
    plt.grid(True, axis='y', alpha=0.3, linestyle=':')
    plt.tight_layout()

    #Retorna los datos y la figura
    return str(data), fig