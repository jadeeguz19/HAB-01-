"""
events.py - Sistema de eventos aleatorios del hábitat
"""
import random


class EventSystem:
    """Genera y aplica eventos aleatorios al hábitat."""

    # Catálogo de eventos: (nombre, probabilidad, efecto en recursos)
    EVENTS = [
        {
            "name": "🌩️ Tormenta Solar",
            "probability": 0.05,
            "effects": {"energy": -30, "crew_health": -5}
        },
        {
            "name": "💨 Fuga de Oxígeno",
            "probability": 0.07,
            "effects": {"oxygen": -25}
        },
        {
            "name": "⚡ Fallo Eléctrico",
            "probability": 0.06,
            "effects": {"energy": -20, "water": -10}
        },
        {
            "name": "🌡️ Fallo Térmico",
            "probability": 0.04,
            "effects": {"temperature": 8, "crew_health": -10}
        },
        {
            "name": "💧 Fuga de Agua",
            "probability": 0.06,
            "effects": {"water": -20}
        },
    ]

    def __init__(self):
        self.active_event = None  # evento actual si hay uno

    def check_for_event(self, habitat) -> str | None:
        """
        Evalúa si ocurre un evento este tick.
        Retorna el nombre del evento o None.
        """
        for event in self.EVENTS:
            if random.random() < event["probability"]:
                self._apply_event(event, habitat)
                self.active_event = event["name"]
                return event["name"]

        self.active_event = None
        return None

    def _apply_event(self, event: dict, habitat):
        """Aplica los efectos del evento al hábitat."""
        for resource, delta in event["effects"].items():
            current = getattr(habitat, resource)
            setattr(habitat, resource, current + delta)