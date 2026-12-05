import tkinter as tk
from tkinter import messagebox

class PokemonClicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Pokémon Clicker")
        self.root.geometry("460x680")
        self.root.configure(bg="#f0f4f8")
        self.root.resizable(False, False)

        # Datos de los iniciales y sus evoluciones
        self.datos_iniciales = {
            "Bulbasaur": {
                "color_fondo": "#e8f5e9",
                "etapas": {
                    1: ("Bulbasaur", "🌱", "#66bb6a"),
                    3: ("Ivysaur", "🌿", "#43a047"),
                    5: ("Venusaur", "🌺", "#2e7d32"),
                    10: ("Mega-Venusaur", "🌴🌸", "#1b5e20")
                }
            },
            "Charmander": {
                "color_fondo": "#ffebee",
                "etapas": {
                    1: ("Charmander", "🔥", "#ef5350"),
                    3: ("Charmeleon", "🦎🔥", "#e53935"),
                    5: ("Charizard", "🐉🔥", "#c62828"),
                    10: ("Mega-Charizard X", "🖤🔥", "#212121")
                }
            },
            "Squirtle": {
                "color_fondo": "#e3f2fd",
                "etapas": {
                    1: ("Squirtle", "💧", "#42a5f5"),
                    3: ("Wartortle", "🐢🌊", "#1e88e5"),
                    5: ("Blastoise", "🐢 cannon", "#1565c0"),
                    10: ("Mega-Blastoise", "💦🚀", "#0d47a1")
                }
            }
        }

        # Variables del jugador
        self.inicial_elegido = None
        self.puntos = 0
        self.poder_clic = 1
        self.puntos_por_segundo = 0
        self.nivel = 1
        self.xp = 0
        self.xp_siguiente_nivel = 20

        # Mejora de clic
        self.costo_mejora_clic = 15

        # Tienda de Pokémon aliados (generan puntos/seg)
        self.tienda_pokemones = [
            {"nombre": "Caterpie 🐛", "costo": 25, "pps": 1, "cantidad": 0},
            {"nombre": "Pikachu ⚡", "costo": 100, "pps": 5, "cantidad": 0},
            {"nombre": "Gengar 👻", "costo": 450, "pps": 20, "cantidad": 0},
            {"nombre": "Snorlax 💤", "costo": 1500, "pps": 75, "cantidad": 0},
            {"nombre": "Mewtwo 🔮", "costo": 5000, "pps": 250, "cantidad": 0}
        ]
        self.botones_tienda = []

        self.mostrar_pantalla_seleccion()

    def mostrar_pantalla_seleccion(self):
        self.frame_seleccion = tk.Frame(self.root, bg="#f0f4f8")
        self.frame_seleccion.pack(expand=True, fill="both")

        tk.Label(
            self.frame_seleccion, text="¡Elige tu Pokémon Inicial!",
            font=("Arial", 20, "bold"), bg="#f0f4f8", fg="#2c3e50"
        ).pack(pady=(60, 10))

        tk.Label(
            self.frame_seleccion, text="Evolucionará a medida que subas de nivel",
            font=("Arial", 11), bg="#f0f4f8", fg="#555"
        ).pack(pady=(0, 30))

        opciones = [
            ("Bulbasaur 🌱", "Bulbasaur", "#43a047"),
            ("Charmander 🔥", "Charmander", "#e53935"),
            ("Squirtle 💧", "Squirtle", "#1e88e5")
        ]

        for texto, clave, color in opciones:
            btn = tk.Button(
                self.frame_seleccion, text=texto, font=("Arial", 16, "bold"),
                bg=color, fg="white", width=18, height=2, cursor="hand2",
                command=lambda c=clave: self.iniciar_juego(c)
            )
            btn.pack(pady=12)

    def iniciar_juego(self, eleccion):
        self.inicial_elegido = eleccion
        self.bg_color = self.datos_iniciales[eleccion]["color_fondo"]
        self.etapas = self.datos_iniciales[eleccion]["etapas"]
        
        self.frame_seleccion.destroy()
        self.root.configure(bg=self.bg_color)
        self.crear_interfaz_juego()
        self.bucle_automatico()

    def crear_interfaz_juego(self):
        nombre, emoji, color = self.etapas[1]

        # Nivel y nombre
        self.lbl_nivel = tk.Label(
            self.root, text=f"Nivel {self.nivel} - {nombre}",
            font=("Arial", 18, "bold"), bg=self.bg_color, fg="#222"
        )
        self.lbl_nivel.pack(pady=(12, 2))

        # XP
        self.lbl_xp = tk.Label(
            self.root, text=f"XP: {self.xp} / {self.xp_siguiente_nivel}",
            font=("Arial", 10), bg=self.bg_color, fg="#444"
        )
        self.lbl_xp.pack()

        # Poké-Puntos
        self.lbl_puntos = tk.Label(
            self.root, text=f"Poké-Puntos: {self.puntos}",
            font=("Arial", 22, "bold"), bg=self.bg_color, fg="#111"
        )
        self.lbl_puntos.pack(pady=10)

        # Estadísticas
        self.lbl_stats = tk.Label(
            self.root,
            text=f"Clic: +{self.poder_clic}  |  Equipo: +{self.puntos_por_segundo}/seg",
            font=("Arial", 10, "italic"), bg=self.bg_color, fg="#333"
        )
        self.lbl_stats.pack(pady=(0, 10))

        # Botón Principal
        self.btn_pokemon = tk.Button(
            self.root, text=f"{emoji}\n¡ENTRENAR!", font=("Arial", 24, "bold"),
            bg=color, fg="white", width=11, height=3, relief="raised", bd=5,
            cursor="hand2", command=self.hacer_clic
        )
        self.btn_pokemon.pack(pady=5)

        # --- SECCIÓN DE TIENDA ---
        frame_tienda = tk.Frame(self.root, bg="white", bd=2, relief="groove")
        frame_tienda.pack(pady=15, padx=20, fill="both", expand=True)

        tk.Label(
            frame_tienda, text="CENTRO DE ENTRENAMIENTO Y EQUIPO",
            font=("Arial", 11, "bold"), bg="white", fg="#2c3e50"
        ).pack(pady=6)

        # Mejora de clic manual
        self.btn_mejora_clic = tk.Button(
            frame_tienda,
            text=f"Entrenar Ataque (+1 Clic) - Costo: {self.costo_mejora_clic}",
            font=("Arial", 9, "bold"), bg="#fff9c4", fg="#333",
            command=self.comprar_mejora_clic
        )
        self.btn_mejora_clic.pack(pady=4, padx=10, fill="x")

        tk.Label(
            frame_tienda, text="--- Reclutar Pokémon (Puntos por segundo) ---",
            font=("Arial", 9), bg="white", fg="#777"
        ).pack(pady=4)

        # Botones para comprar Pokémon del equipo
        for idx, poke in enumerate(self.tienda_pokemones):
            btn = tk.Button(
                frame_tienda,
                text=f"{poke['nombre']} (x{poke['cantidad']}) | +{poke['pps']}/s | Costo: {poke['costo']}",
                font=("Arial", 9, "bold"), bg="#f1f8e9", fg="#1b5e20",
                command=lambda i=idx: self.comprar_pokemon(i)
            )
            btn.pack(pady=3, padx=10, fill="x")
            self.botones_tienda.append(btn)

    def hacer_clic(self):
        self.puntos += self.poder_clic
        self.ganar_xp(1)
        self.actualizar_pantalla()

    def ganar_xp(self, cantidad):
        self.xp += cantidad
        if self.xp >= self.xp_siguiente_nivel:
            self.subir_nivel()

    def subir_nivel(self):
        self.nivel += 1
        self.xp = 0
        self.xp_siguiente_nivel = int(self.xp_siguiente_nivel * 1.5)
        self.poder_clic += 1

        if self.nivel in self.etapas:
            nombre, emoji, color = self.etapas[self.nivel]
            self.btn_pokemon.config(text=f"{emoji}\n¡ENTRENAR!", bg=color)
            messagebox.showinfo("¡Evolución!", f"¡Tu compañero evolucionó a {nombre}!")

    def comprar_mejora_clic(self):
        if self.puntos >= self.costo_mejora_clic:
            self.puntos -= self.costo_mejora_clic
            self.poder_clic += 1
            self.costo_mejora_clic = int(self.costo_mejora_clic * 1.6)
            self.actualizar_pantalla()

    def comprar_pokemon(self, indice):
        poke = self.tienda_pokemones[indice]
        if self.puntos >= poke["costo"]:
            self.puntos -= poke["costo"]
            poke["cantidad"] += 1
            self.puntos_por_segundo += poke["pps"]
            poke["costo"] = int(poke["costo"] * 1.45)
            self.actualizar_pantalla()

    def bucle_automatico(self):
        if self.puntos_por_segundo > 0:
            self.puntos += self.puntos_por_segundo
            self.ganar_xp(1)
            self.actualizar_pantalla()
        self.root.after(1000, self.bucle_automatico)

    def obtener_nombre_actual(self):
        nombre_actual = self.inicial_elegido
        for lvl, datos in sorted(self.etapas.items()):
            if self.nivel >= lvl:
                nombre_actual = datos[0]
        return nombre_actual

    def actualizar_pantalla(self):
        nombre = self.obtener_nombre_actual()
        self.lbl_nivel.config(text=f"Nivel {self.nivel} - {nombre}")
        self.lbl_xp.config(text=f"XP: {self.xp} / {self.xp_siguiente_nivel}")
        self.lbl_puntos.config(text=f"Poké-Puntos: {self.puntos}")
        self.lbl_stats.config(text=f"Clic: +{self.poder_clic}  |  Equipo: +{self.puntos_por_segundo}/seg")
        
        self.btn_mejora_clic.config(text=f"Entrenar Ataque (+1 Clic) - Costo: {self.costo_mejora_clic}")

        for idx, poke in enumerate(self.tienda_pokemones):
            self.botones_tienda[idx].config(
                text=f"{poke['nombre']} (x{poke['cantidad']}) | +{poke['pps']}/s | Costo: {poke['costo']}"
            )

if __name__ == "__main__":
    ventana = tk.Tk()
    app = PokemonClicker(ventana)
    ventana.mainloop()
