from simulation.events import EventSystem

"""
habitat.py - Lógica principal del hábitat espacial
"""
class Habitat:
    """Representa el hábitat espacial y gestiona todos sus recursos."""

    def __init__(self):
        self.day = 1
        self.tick = 0          # contador interno de ciclos
        self.oxygen = 100.0    # porcentaje
        self.energy = 100.0    # porcentaje
        self.water = 100.0     # porcentaje
        self.temperature = 22.0  # grados Celsius
        self.crew_health = 100.0
        self.alerts = []
        self.game_over = False
        self.event_system = EventSystem()
        self.current_event = None  

    def update(self):
        """Avanza un ciclo de simulación. Se llama cada pocos segundos."""
        if self.game_over:
            return

        self.tick += 1

        # Consumo gradual de recursos
        self.oxygen -= 0.5
        self.energy -= 0.3
        self.water -= 0.2

        # Cada 10 ticks = 1 día
        if self.tick % 10 == 0:
            self.day += 1

        # Verificar condiciones críticas
        self.current_event = self.event_system.check_for_event(self)
        self._check_critical()

    def _check_critical(self):
        """Revisa si algún recurso alcanzó niveles peligrosos."""
        self.alerts = []  # limpia alertas anteriores

        if self.oxygen <= 20:
            self.alerts.append("⚠️ OXÍGENO CRÍTICO")
        if self.energy <= 20:
            self.alerts.append("⚠️ ENERGÍA CRÍTICA")
        if self.water <= 20:
            self.alerts.append("⚠️ AGUA CRÍTICA")

        # Condición de fin de juego
        if self.oxygen <= 0 or self.crew_health <= 0:
            self.game_over = True
            self.alerts.append("💀 MISIÓN FALLIDA")

        # Clamp: que ningún valor pase de 100 o baje de 0
        self.oxygen = max(0, min(100, self.oxygen))
        self.energy = max(0, min(100, self.energy))
        self.water = max(0, min(100, self.water))

    def get_status(self) -> dict:
        """Retorna el estado actual para que la UI lo lea."""
        return {
            "day": self.day,
            "oxygen": round(self.oxygen, 1),
            "energy": round(self.energy, 1),
            "water": round(self.water, 1),
            "temperature": round(self.temperature, 1),
            "crew_health": round(self.crew_health, 1),
            "alerts": self.alerts,
            "game_over": self.game_over,
            "current_event": self.current_event,
        }

    def repair_system(self):
        """Repara sistemas: consume energía pero recupera recursos."""
        if self.energy >= 20:
            self.energy -= 15
            self.oxygen = min(100, self.oxygen + 20)
            self.water = min(100, self.water + 10)

    def activate_solar_panels(self):
        """Genera energía solar."""
        self.energy = min(100, self.energy + 25)

    def perform_eva(self):
        """EVA (caminata espacial): riesgosa pero puede reparar el exterior."""
        self.oxygen -= 10
        self.crew_health -= 5
        self.energy = min(100, self.energy + 15)