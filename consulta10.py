import matplotlib.pyplot as plt
import pandas as pd

def consulta10(df):
    #Asegura que la columna Survived sea numerica
    df["Survived"] = pd.to_numeric(df["Survived"], errors="coerce")

    #Calcula porcentaje de supervivencia agrupando por sexo y clase
    data = df.groupby(["Sex", "Pclass"])["Survived"].mean() * 100

    #Crea la figura del grafico
    fig = plt.figure(figsize=(10, 6))
    
    #Grafico de barras con colores diferenciados
    data.plot(kind="bar", color=['coral', 'steelblue', 'seagreen', 'gold', 'mediumpurple', 'teal'], edgecolor='black')
    
    #Etiquetas de los ejes
    plt.xlabel('Sexo y Clase del pasajero')
    plt.ylabel('Porcentaje de supervivencia (%)')
    plt.title('Porcentaje de supervivencia por sexo y clase en el Titanic', fontweight='bold')
    
    #Muestra los valores exactos sobre cada barra
    for i, v in enumerate(data):
        plt.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=9)
    
    #Rotula las etiquetas del eje X para mejor legibilidad
    plt.xticks(rotation=45, ha='right')
    
    #Añade linea de referencia en 50%
    plt.axhline(y=50, color='red', linestyle='--', linewidth=1, alpha=0.5)
    
    #Añade cuadricula en el eje Y
    plt.grid(True, axis='y', alpha=0.3, linestyle=':')
    plt.ylim(0, 100)
    plt.tight_layout()

    #Retorna los datos y la figura
    return str(data), fig