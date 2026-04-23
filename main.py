import customtkinter as ctk
import pandas as pd
import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import messagebox
import threading

from login import validar_login
from consulta1 import consulta1
from consulta2 import consulta2
from consulta3 import consulta3
from consulta4 import consulta4
from consulta5 import consulta5
from consulta6 import consulta6
from consulta7 import consulta7
from consulta8 import consulta8
from consulta9 import consulta9
from consulta10 import consulta10

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

ruta = os.path.join(os.path.dirname(__file__), "titanic.csv")
df = pd.read_csv(ruta)


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("1200x700")
        self.title("Sistema de Consultas Titanic")
        self.minsize(900, 500)
        
        #Configurar grid responsivo
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        self.current_button = None
        self.login_frame()

    def login_frame(self):
        self.clear()
        
        #Frame centrado para login
        login_container = ctk.CTkFrame(self)
        login_container.place(relx=0.5, rely=0.5, anchor="center")
        
        ctk.CTkLabel(login_container, text="Sistema de Consultas Titanic", 
                    font=("Arial", 24, "bold")).pack(pady=(30, 20))
        
        ctk.CTkLabel(login_container, text="Usuario:").pack(anchor="w", padx=20)
        self.user = ctk.CTkEntry(login_container, placeholder_text="Ingrese su usuario", width=250)
        self.user.pack(pady=(5, 15), padx=20)
        
        ctk.CTkLabel(login_container, text="Contraseña:").pack(anchor="w", padx=20)
        self.password = ctk.CTkEntry(login_container, placeholder_text="Ingrese su contraseña", 
                                    show="*", width=250)
        self.password.pack(pady=(5, 20), padx=20)
        
        #Checkbox para mostrar contraseña
        self.show_pwd = ctk.BooleanVar()
        def toggle_password():
            self.password.configure(show="" if self.show_pwd.get() else "*")
        
        ctk.CTkCheckBox(login_container, text="Mostrar contraseña", 
                       variable=self.show_pwd, command=toggle_password).pack(pady=(0, 20))
        
        ctk.CTkButton(login_container, text="Iniciar Sesion", 
                     command=self.login, width=200, height=40).pack(pady=(0, 30))
        
        #Bind Enter key
        self.user.bind("<Return>", lambda e: self.login())
        self.password.bind("<Return>", lambda e: self.login())

    def login(self):
        if validar_login(self.user.get(), self.password.get()):
            self.menu()
        else:
            messagebox.showerror("Error de Autenticacion", 
                               "Usuario o contraseña incorrectos")

    def menu(self):
        self.clear()
        
        #Panel lateral izquierdo
        sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        
        ctk.CTkLabel(sidebar, text="Consultas Disponibles", 
                    font=("Arial", 16, "bold")).pack(pady=(20, 15))
        
        ctk.CTkLabel(sidebar, text="Seleccione una consulta:", 
                    font=("Arial", 12)).pack(pady=(0, 10))
        
        ctk.CTkFrame(sidebar, height=2).pack(fill="x", padx=10, pady=10)
        
        #Botones de consulta con nombres descriptivos
        consultas = [
            ("Consulta 1: Supervivientes por clase", consulta1),
            ("Consulta 2: Distribucion por edad", consulta2),
            ("Consulta 3: Tarifas promedio", consulta3),
            ("Consulta 4: Puerto de embarque", consulta4),
            ("Consulta 5: Familia a bordo", consulta5),
            ("Consulta 6: Correlacion variables", consulta6),
            ("Consulta 7: Distribucion genero", consulta7),
            ("Consulta 8: Analisis edad vs tarifa", consulta8),
            ("Consulta 9: Porcentaje supervivencia", consulta9),
            ("Consulta 10: Porcentaje de Supervivencia (%)", consulta10)
        ]
        
        self.buttons = []
        for nombre, func in consultas:
            btn = ctk.CTkButton(
                sidebar,
                text=nombre,
                command=lambda f=func, n=nombre: self.mostrar(f, n),
                height=45,
                anchor="w",
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray70", "gray30")
            )
            btn.pack(fill="x", padx=10, pady=3)
            self.buttons.append(btn)
        
        #Boton de cerrar sesion al final
        ctk.CTkFrame(sidebar, height=2).pack(fill="x", padx=10, pady=(20, 10))
        ctk.CTkButton(sidebar, text="Cerrar Sesion", 
                     command=self.login_frame, 
                     fg_color="red", hover_color="darkred",
                     height=40).pack(fill="x", padx=10, pady=10)
        
        #Panel de contenido principal
        self.main_content = ctk.CTkFrame(self)
        self.main_content.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        
        #Bienvenida inicial
        welcome_frame = ctk.CTkFrame(self.main_content)
        welcome_frame.pack(expand=True)
        
        ctk.CTkLabel(welcome_frame, text="Seleccione una consulta del panel izquierdo para comenzar", 
                    font=("Arial", 20)).pack(pady=20)
        ctk.CTkLabel(welcome_frame, text=f"Usuario: {self.user.get()}", 
                    font=("Arial", 12)).pack(pady=10)

    def mostrar(self, func, nombre_consulta):
        #Limpiar contenido anterior
        for w in self.main_content.winfo_children():
            w.destroy()
        
        #Resaltar boton activo
        for btn in self.buttons:
            if btn.cget("text") == nombre_consulta:
                btn.configure(fg_color=("gray60", "gray40"))
                self.current_button = btn
            else:
                btn.configure(fg_color="transparent")
        
        #Frame para el contenido
        content_frame = ctk.CTkFrame(self.main_content)
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        #Header con titulo de consulta
        header = ctk.CTkFrame(content_frame)
        header.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(header, text=nombre_consulta, 
                    font=("Arial", 18, "bold")).pack(side="left", padx=10)
        
        #Indicador de carga
        loading_label = ctk.CTkLabel(header, text="Cargando...", 
                                     font=("Arial", 12, "italic"))
        loading_label.pack(side="right", padx=10)
        
        #Frame para resultados
        results_frame = ctk.CTkFrame(content_frame)
        results_frame.pack(fill="both", expand=True)
        
        def ejecutar_consulta():
            try:
                texto, fig = func(df.copy())
                
                #Actualizar UI en el hilo principal
                self.after(0, lambda: mostrar_resultados(texto, fig))
            except Exception as e:
                self.after(0, lambda: messagebox.showerror("Error", f"Error al ejecutar consulta:\n{str(e)}"))
            finally:
                self.after(0, lambda: loading_label.pack_forget())
        
        def mostrar_resultados(texto, fig):
            #Panel de texto con scroll
            text_frame = ctk.CTkFrame(results_frame)
            text_frame.pack(fill="x", pady=(0, 10))
            
            ctk.CTkLabel(text_frame, text="Resultados:", 
                        font=("Arial", 14, "bold")).pack(anchor="w", padx=5, pady=(5, 0))
            
            text_box = ctk.CTkTextbox(text_frame, height=150, font=("Consolas", 11))
            text_box.pack(fill="x", padx=5, pady=5)
            text_box.insert("0.0", texto)
            text_box.configure(state="disabled")
            
            #Panel de grafico
            if fig:
                fig_frame = ctk.CTkFrame(results_frame)
                fig_frame.pack(fill="both", expand=True)
                
                ctk.CTkLabel(fig_frame, text="Visualizacion Grafica:", 
                            font=("Arial", 14, "bold")).pack(anchor="w", padx=5, pady=(5, 0))
                
                canvas = FigureCanvasTkAgg(fig, master=fig_frame)
                canvas.draw()
                canvas.get_tk_widget().pack(fill="both", expand=True, padx=5, pady=5)
                
                #Boton para guardar grafico
                def guardar_grafico():
                    from tkinter import filedialog
                    archivo = filedialog.asksaveasfilename(
                        defaultextension=".png",
                        filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
                    )
                    if archivo:
                        fig.savefig(archivo, dpi=300, bbox_inches="tight")
                        messagebox.showinfo("Exito", f"Grafico guardado en:\n{archivo}")
                
                ctk.CTkButton(fig_frame, text="Guardar Grafico", 
                             command=guardar_grafico, 
                             height=30, width=120).pack(pady=10)
        
        #Ejecutar consulta en hilo separado
        threading.Thread(target=ejecutar_consulta, daemon=True).start()

    def clear(self):
        for w in self.winfo_children():
            w.destroy()


app = App()
app.mainloop()