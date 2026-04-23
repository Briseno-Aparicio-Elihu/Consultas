import matplotlib.pyplot as plt

def consulta5(df):
    #Cuenta cuantos pasajeros hay en cada clase (1ra, 2da, 3ra)
    data = df["Pclass"].value_counts().sort_index()

    #Crea la figura del grafico
    fig = plt.figure(figsize=(7, 5))
    
    data.plot(kind="bar", color=['gold', 'silver', '#cd7f32'], edgecolor='black')
    
    #Etiquetas de los ejes
    plt.xlabel('Clase del pasajero')
    plt.ylabel('Cantidad de pasajeros')
    plt.title('Distribucion de pasajeros por clase en el Titanic', fontweight='bold')
    
    #Muestra los valores exactos sobre cada barra
    for i, v in enumerate(data):
        plt.text(i, v + 5, str(v), ha='center', fontweight='bold')
    
    #Renombra las etiquetas del eje X para mejor claridad
    plt.xticks([0, 1, 2], ['1ra Clase', '2da Clase', '3ra Clase'], rotation=0)
    
    #Añade cuadricula sutil en el eje Y
    plt.grid(True, axis='y', alpha=0.3, linestyle=':')
    plt.tight_layout()

    #Retorna los datos y la figura
    return str(data), fig