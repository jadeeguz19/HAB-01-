"""
app.py - Ventana principal de la aplicación
"""
import customtkinter as ctk
from simulation.habitat import Habitat

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class SpaceHabitatApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("HAB-01 Space Habitat Simulator")
        self.geometry("900x650")
        self.resizable(False, False)
        self.habitat = Habitat()
        self.event_count = 0
        self._build_header()
        self._build_main_area()
        self._build_intro_screen()

    def _build_intro_screen(self):
        """Pantalla de inicio antes de la misión."""
        self.intro_frame = ctk.CTkFrame(self, fg_color="#0a0a1a")
        self.intro_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        ctk.CTkLabel(
            self.intro_frame,
            text="🛸",
            font=ctk.CTkFont(size=80)
        ).pack(pady=(80, 10))

        ctk.CTkLabel(
            self.intro_frame,
            text="HAB-01",
            font=ctk.CTkFont(family="Jura", size=52, weight="bold"),
            text_color="#00d4ff"
        ).pack()

        ctk.CTkLabel(
            self.intro_frame,
            text="SPACE HABITAT SIMULATOR",
            font=ctk.CTkFont(family="Jura", size=16),
            text_color="#aaaaaa"
        ).pack(pady=(0, 40))

        ctk.CTkLabel(
            self.intro_frame,
            text="Gestiona los recursos del hábitat y sobrevive\nel mayor número de días posible.",
            font=ctk.CTkFont(family="Jura", size=13),
            text_color="#666666",
            justify="center"
        ).pack(pady=(0, 50))

        ctk.CTkButton(
            self.intro_frame,
            text="⚡ INICIAR MISIÓN",
            font=ctk.CTkFont(family="Jura", size=15, weight="bold"),
            fg_color="#0d1f3c",
            hover_color="#1a3a6e",
            border_width=1,
            border_color="#00d4ff",
            height=50,
            width=250,
            command=self._start_mission
        ).pack()

    def _start_mission(self):
        """Oculta la intro y arranca la simulación."""
        self.intro_frame.destroy()
        self._update_loop()

    def _build_header(self):
        header = ctk.CTkFrame(self, height=60, fg_color="#0a0a1a")
        header.pack(fill="x")
        ctk.CTkLabel(
            header,
            text="🛸 HAB-01 SPACE HABITAT SIMULATOR",
            font=ctk.CTkFont(family="Jura", size=18, weight="bold"),
            text_color="#00d4ff"
        ).pack(side="left", padx=20, pady=15)
        self.day_label = ctk.CTkLabel(
            header,
            text="DÍA: 1",
            font=ctk.CTkFont(family="Jura", size=14),
            text_color="#ffffff"
        )
        self.day_label.pack(side="right", padx=20)

    def _build_main_area(self):
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=15, pady=10)

        self.left_panel = ctk.CTkFrame(main, fg_color="#0d1117")
        self.left_panel.pack(side="left", fill="both", expand=True, padx=(0, 8))
        ctk.CTkLabel(
            self.left_panel,
            text="RECURSOS DEL SISTEMA",
            font=ctk.CTkFont(family="Jura", size=12, weight="bold"),
            text_color="#00d4ff"
        ).pack(pady=(15, 10))

        self.resource_bars = {}
        self._add_resource_bar("oxygen", "🫧 OXÍGENO", "#00ff88")
        self._add_resource_bar("energy", "⚡ ENERGÍA", "#ffcc00")
        self._add_resource_bar("water", "💧 AGUA", "#00aaff")
        self._add_resource_bar("crew_health", "❤️ SALUD TRIPULACIÓN", "#ff4466")
        self._add_resource_bar("temperature", "🌡️ TEMPERATURA", "#ff6600")

        self.right_panel = ctk.CTkFrame(main, fg_color="#0d1117", width=280)
        self.right_panel.pack(side="right", fill="y", padx=(8, 0))
        self.right_panel.pack_propagate(False)
        ctk.CTkLabel(
            self.right_panel,
            text="PANEL DE CONTROL",
            font=ctk.CTkFont(family="Jura", size=12, weight="bold"),
            text_color="#00d4ff"
        ).pack(pady=(15, 10))

        self._add_action_button("🔧 Reparar Sistemas", self._repair)
        self._add_action_button("☀️ Paneles Solares", self._solar)
        self._add_action_button("🚀 Realizar EVA", self._eva)
        self._add_action_button("🔍 Diagnóstico", self._diagnostico)

        ctk.CTkLabel(
            self.right_panel,
            text="ALERTAS",
            font=ctk.CTkFont(family="Jura", size=12, weight="bold"),
            text_color="#ff4444"
        ).pack(pady=(20, 5))

        self.alert_box = ctk.CTkTextbox(
            self.right_panel,
            height=180,
            font=ctk.CTkFont(family="Jura", size=11),
            fg_color="#0a0a1a",
            text_color="#ff4444"
        )
        self.alert_box.pack(fill="x", padx=15)

        self.event_counter_label = ctk.CTkLabel(
            self.right_panel,
            text="Eventos: 0",
            font=ctk.CTkFont(family="Jura", size=11),
            text_color="#888888"
        )
        self.event_counter_label.pack(pady=(10, 5))

    def _add_resource_bar(self, key, label, color):
        frame = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        frame.pack(fill="x", padx=15, pady=6)
        ctk.CTkLabel(
            frame, text=label,
            font=ctk.CTkFont(family="Jura", size=11),
            text_color="#aaaaaa"
        ).pack(anchor="w")
        bar = ctk.CTkProgressBar(frame, progress_color=color, height=18)
        bar.pack(fill="x", pady=2)
        bar.set(1.0)
        val_label = ctk.CTkLabel(
            frame, text="100%",
            font=ctk.CTkFont(family="Jura", size=10),
            text_color=color
        )
        val_label.pack(anchor="e")
        self.resource_bars[key] = (bar, val_label)

    def _add_action_button(self, text, command):
        ctk.CTkButton(
            self.right_panel,
            text=text,
            command=command,
            font=ctk.CTkFont(family="Jura", size=12),
            fg_color="#1a1a2e",
            hover_color="#16213e",
            border_width=1,
            border_color="#00d4ff",
            height=40
        ).pack(fill="x", padx=15, pady=5)

    def _repair(self):
        self.habitat.repair_system()

    def _solar(self):
        self.habitat.activate_solar_panels()

    def _eva(self):
        self.habitat.perform_eva()

    def _diagnostico(self):
        status = self.habitat.get_status()
        recursos = {
            "Oxígeno": status["oxygen"],
            "Energía": status["energy"],
            "Agua": status["water"],
        }
        critico = min(recursos, key=recursos.get)
        self.alert_box.delete("1.0", "end")
        self.alert_box.insert("end", "🔍 DIAGNÓSTICO\n\n")
        self.alert_box.insert("end", f"Prioridad: {critico}\n")
        for nombre, valor in recursos.items():
            estado = "OK" if valor > 50 else "⚠️ BAJO" if valor > 20 else "🔴 CRÍTICO"
            self.alert_box.insert("end", f"{nombre}: {valor}% {estado}\n")

    def _update_loop(self):
        self.habitat.update()
        status = self.habitat.get_status()
        self._refresh_ui(status)
        if not status['game_over']:
            self.after(1000, self._update_loop)

    def _refresh_ui(self, status):
        self.day_label.configure(text=f"DÍA: {status['day']}")

        for key, (bar, label) in self.resource_bars.items():
            if key == "temperature":
                value = status[key] / 50
                bar.set(max(0, min(1, value)))
                label.configure(text=f"{status[key]}°C")
            else:
                value = status[key] / 100
                bar.set(max(0, min(1, value)))
                label.configure(text=f"{status[key]}%")

        if status['current_event']:
            self.event_count += 1
            self.event_counter_label.configure(text=f"Eventos: {self.event_count}")

        self.alert_box.delete("1.0", "end")
        if status['current_event']:
            self.alert_box.insert("end", f"🚨 {status['current_event']}\n\n")
        for alert in status['alerts']:
            self.alert_box.insert("end", f"{alert}\n")

        if status['game_over']:
            self._show_game_over(status['day'])

    def _show_game_over(self, days):
        overlay = ctk.CTkToplevel(self)
        overlay.title("MISIÓN FALLIDA")
        overlay.geometry("400x320")
        overlay.resizable(False, False)
        overlay.grab_set()
        ctk.CTkLabel(
            overlay,
            text="💀",
            font=ctk.CTkFont(size=60)
        ).pack(pady=(30, 5))
        ctk.CTkLabel(
            overlay,
            text="MISIÓN FALLIDA",
            font=ctk.CTkFont(family="Jura", size=22, weight="bold"),
            text_color="#ff4444"
        ).pack()
        ctk.CTkLabel(
            overlay,
            text=f"Sobreviviste {days} día(s)",
            font=ctk.CTkFont(family="Jura", size=14),
            text_color="#aaaaaa"
        ).pack(pady=5)
        ctk.CTkLabel(
            overlay,
            text=f"Eventos ocurridos: {self.event_count}",
            font=ctk.CTkFont(family="Jura", size=12),
            text_color="#888888"
        ).pack(pady=2)
        ctk.CTkButton(
            overlay,
            text="🔄 Reintentar",
            font=ctk.CTkFont(family="Jura", size=13),
            fg_color="#1a1a2e",
            border_width=1,
            border_color="#00d4ff",
            command=lambda: [overlay.destroy(), self._restart()]
        ).pack(pady=15)

    def _restart(self):
        self.event_count = 0
        self.event_counter_label.configure(text="Eventos: 0")
        self.habitat = Habitat()
        self._update_loop()