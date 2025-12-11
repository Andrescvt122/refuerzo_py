import re
from collections import Counter, defaultdict

CLASES_VALIDAS = {"ZUMBA", "SPINNING", "YOGA"}
PATRON_HORA = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")  # HH:MM 00:00-23:59


def normalizar_clase(tipo_clase: str) -> str:
    return tipo_clase.strip().upper()


def validar_nombre(nombre: str) -> str:
    if nombre is None:
        raise ValueError("El nombre no puede ser None.")
    nombre = nombre.strip()
    if not nombre:
        raise ValueError("El nombre no puede estar vacío.")
    return nombre


def validar_clase(tipo_clase: str) -> str:
    if tipo_clase is None:
        raise ValueError("La clase no puede ser None.")
    tipo = normalizar_clase(tipo_clase)
    if tipo not in CLASES_VALIDAS:
        raise ValueError(f"Clase inválida. Opciones: {', '.join(sorted(CLASES_VALIDAS))}.")
    return tipo


def validar_hora(hora: str) -> str:
    if hora is None:
        raise ValueError("La hora no puede ser None.")
    hora = hora.strip()
    if not PATRON_HORA.match(hora):
        raise ValueError("Hora inválida. Debe estar en formato HH:MM (00:00 a 23:59).")
    return hora


class SistemaReservasGimnasio:
    """
    Reserva = dict con llaves: nombre, clase, hora
    Reglas:
      - nombre no vacío
      - clase en {ZUMBA, SPINNING, YOGA}
      - hora con formato HH:MM
      - no se permite duplicado exacto (mismo usuario + misma clase + misma hora)
    """

    def __init__(self):
        self._reservas = []  # lista de dicts

    def registrar_reserva(self, nombre: str, tipo_clase: str, hora: str) -> None:
        nombre = validar_nombre(nombre)
        tipo = validar_clase(tipo_clase)
        hora = validar_hora(hora)

        if self._existe_reserva(nombre, tipo, hora):
            raise ValueError("Reserva duplicada: el usuario ya reservó esa clase a esa hora.")

        self._reservas.append({"nombre": nombre, "clase": tipo, "hora": hora})

    def _existe_reserva(self, nombre: str, tipo: str, hora: str) -> bool:
        return any(r["nombre"] == nombre and r["clase"] == tipo and r["hora"] == hora for r in self._reservas)

    def consultar_por_usuario(self, nombre: str):
        nombre = validar_nombre(nombre)
        return [r.copy() for r in self._reservas if r["nombre"] == nombre]

    def eliminar_reserva(self, nombre: str, tipo_clase: str, hora: str) -> bool:
        nombre = validar_nombre(nombre)
        tipo = validar_clase(tipo_clase)
        hora = validar_hora(hora)

        for i, r in enumerate(self._reservas):
            if r["nombre"] == nombre and r["clase"] == tipo and r["hora"] == hora:
                del self._reservas[i]
                return True
        return False

    def ver_todas(self):
        return [r.copy() for r in self._reservas]

    def reporte_del_dia(self):
        total = len(self._reservas)

        if total == 0:
            return {
                "total_reservas": 0,
                "clase_mas_reservada": None,
                "horas_con_mas_demanda": [],
                "usuarios_con_mas_de_una_clase": [],
            }

        conteo_clases = Counter(r["clase"] for r in self._reservas)
        max_clase = max(conteo_clases.values())
        clases_top = sorted([c for c, n in conteo_clases.items() if n == max_clase])

        conteo_horas = Counter(r["hora"] for r in self._reservas)
        max_hora = max(conteo_horas.values())
        horas_top = sorted([h for h, n in conteo_horas.items() if n == max_hora])

        # Usuarios con más de una clase reservada (clases distintas) en el día
        clases_por_usuario = defaultdict(set)
        for r in self._reservas:
            clases_por_usuario[r["nombre"]].add(r["clase"])
        usuarios_multi = sorted([u for u, clases in clases_por_usuario.items() if len(clases) > 1])

        return {
            "total_reservas": total,
            "clase_mas_reservada": clases_top[0] if len(clases_top) == 1 else clases_top,  # si hay empate, lista
            "horas_con_mas_demanda": horas_top,  # puede haber empate
            "usuarios_con_mas_de_una_clase": usuarios_multi,
        }


# -------------------------
# DEMO / PRUEBAS RÁPIDAS
# -------------------------
if __name__ == "__main__":
    sistema = SistemaReservasGimnasio()

    # Registrar reservas
    sistema.registrar_reserva("Ana", "Zumba", "08:00")
    sistema.registrar_reserva("Ana", "Yoga", "09:00")
    sistema.registrar_reserva("Luis", "Spinning", "08:00")
    sistema.registrar_reserva("Marta", "Zumba", "08:00")
    sistema.registrar_reserva("Pedro", "Zumba", "18:30")

    # Consultar por usuario
    print("Reservas de Ana:", sistema.consultar_por_usuario("Ana"))

    # Ver todas
    print("\nTodas las reservas:")
    for r in sistema.ver_todas():
        print(r)

    # Eliminar una reserva
    ok = sistema.eliminar_reserva("Pedro", "Zumba", "18:30")
    print("\nEliminación Pedro/Zumba/18:30:", "OK" if ok else "No encontrada")

    # Reporte del día
    print("\nReporte del día:")
    print(sistema.reporte_del_dia())
