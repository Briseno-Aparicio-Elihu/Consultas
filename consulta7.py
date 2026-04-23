import matplotlib.pyplot as plt

def consulta7(df):
    #Calcula la edad promedio de hombres y mujeres
    data = df.groupby("Sex")["Age"].mean()

    #Crea la figura del grafico
    fig = plt.figure(figsize=(6, 5))
    
    #Grafico de barras
    data.plot(kind="bar", color=['coral', 'steelblue'], edgecolor='black')
    
    #Etiquetas de los ejes
    plt.xlabel('Sexo')
    plt.ylabel('Edad promedio (años)')
    plt.title('Edad promedio por género en el Titanic', fontweight='bold')
    
    #Muestra los valores exactos sobre cada barra
    for i, v in enumerate(data):
        plt.text(i, v + 0.5, f'{v:.1f}', ha='center', fontweight='bold')
    
    #Rotula las etiquetas del eje X
    plt.xticks(rotation=0)
    
    #Añade cuadricula en el eje Y
    plt.grid(True, axis='y', alpha=0.3, linestyle=':')
    plt.tight_layout()

    #Retorna los datos y la figura
    return str(data), fig