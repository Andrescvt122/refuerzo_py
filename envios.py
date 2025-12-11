from collections import Counter


ESTADOS_VALIDOS = {
    "PENDIENTE": "Pendiente",
    "EN TRANSITO": "En tránsito",   # guardamos sin acento para simplificar
    "ENTREGADO": "Entregado",
}


def normalizar_estado(estado: str) -> str:
    if estado is None:
        raise ValueError("El estado no puede ser None.")
    e = estado.strip().upper()
    # quitar acentos básicos
    e = (e.replace("Á", "A")
           .replace("É", "E")
           .replace("Í", "I")
           .replace("Ó", "O")
           .replace("Ú", "U"))
    if e not in ESTADOS_VALIDOS:
        raise ValueError(
            "Estado inválido. Valores permitidos: Pendiente, En tránsito, Entregado."
        )
    return e  # clave normalizada interna


def validar_texto_no_vacio(valor: str, campo: str) -> str:
    if valor is None:
        raise ValueError(f"El campo '{campo}' no puede ser None.")
    valor = valor.strip()
    if not valor:
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return valor


def validar_peso(peso) -> float:
    """
    Acepta peso como número o cadena.
    Debe ser numérico y > 0.
    """
    if peso is None:
        raise ValueError("El peso no puede ser None.")
    try:
        p = float(peso)
    except (TypeError, ValueError):
        raise ValueError("El peso debe ser un valor numérico.")
    if p <= 0:
        raise ValueError("El peso debe ser mayor a 0.")
    return p


class SistemaEnviosPaqueteria:
    """
    Gestiona paquetes enviados durante el día.

    Cada paquete es un dict con:
        - id: int (autoincremental, único)
        - remitente: str
        - ciudad_destino: str
        - peso: float
        - estado: str (clave normalizada: 'PENDIENTE', 'EN TRANSITO', 'ENTREGADO')
    """

    def __init__(self):
        self._paquetes = []      # lista de dicts
        self._siguiente_id = 1   # ID autoincremental

    # ---------------------------
    # 1. Registrar un paquete
    # ---------------------------
    def registrar_paquete(self, remitente: str, ciudad_destino: str, peso, estado: str):
        remitente = validar_texto_no_vacio(remitente, "remitente")
        ciudad_destino = validar_texto_no_vacio(ciudad_destino, "ciudad_destino")
        peso_validado = validar_peso(peso)
        estado_norm = normalizar_estado(estado)

        paquete = {
            "id": self._siguiente_id,
            "remitente": remitente,
            "ciudad_destino": ciudad_destino,
            "peso": peso_validado,
            "estado": estado_norm,
        }
        self._paquetes.append(paquete)
        self._siguiente_id += 1

        return paquete["id"]  # devolvemos el ID asignado

    # ---------------------------
    # 2. Consultar paquete por ID
    # ---------------------------
    def consultar_por_id(self, paquete_id: int):
        for p in self._paquetes:
            if p["id"] == paquete_id:
                # devolvemos una copia para no exponer la interna
                return p.copy()
        return None

    # ---------------------------
    # 3. Actualizar estado del envío
    # ---------------------------
    def actualizar_estado(self, paquete_id: int, nuevo_estado: str) -> bool:
        estado_norm = normalizar_estado(nuevo_estado)
        for p in self._paquetes:
            if p["id"] == paquete_id:
                p["estado"] = estado_norm
                return True
        return False  # no encontrado

    # ---------------------------
    # 4. Cancelar envío (eliminar)
    # ---------------------------
    def cancelar_envio(self, paquete_id: int) -> bool:
        for i, p in enumerate(self._paquetes):
            if p["id"] == paquete_id:
                del self._paquetes[i]
                return True
        return False

    # ---------------------------
    # 5. Mostrar todos los paquetes
    # ---------------------------
    def mostrar_todos(self):
        return [p.copy() for p in self._paquetes]

    # ---------------------------
    # 6. Reporte
    # ---------------------------
    def generar_reporte(self):
        total = len(self._paquetes)

        if total == 0:
            return {
                "total_envios": 0,
                "promedio_peso": 0,
                "ciudad_con_mas_envios": None,
                "cantidad_por_estado": {
                    "Pendiente": 0,
                    "En tránsito": 0,
                    "Entregado": 0,
                },
            }

        # Total envíos
        total_envios = total

        # Promedio de peso
        suma_pesos = sum(p["peso"] for p in self._paquetes)
        promedio_peso = suma_pesos / total_envios

        # Ciudad con más envíos
        conteo_ciudades = Counter(p["ciudad_destino"] for p in self._paquetes)
        max_ciudad = max(conteo_ciudades.values())
        ciudades_top = [c for c, n in conteo_ciudades.items() if n == max_ciudad]
        ciudades_top.sort()
        ciudad_con_mas_envios = (
            ciudades_top[0] if len(ciudades_top) == 1 else ciudades_top
        )

        # Cantidad por estado (usando nombres bonitos)
        conteo_estados = Counter(p["estado"] for p in self._paquetes)
        cantidad_por_estado = {
            ESTADOS_VALIDOS["PENDIENTE"]: conteo_estados.get("PENDIENTE", 0),
            ESTADOS_VALIDOS["EN TRANSITO"]: conteo_estados.get("EN TRANSITO", 0),
            ESTADOS_VALIDOS["ENTREGADO"]: conteo_estados.get("ENTREGADO", 0),
        }

        return {
            "total_envios": total_envios,
            "promedio_peso": promedio_peso,
            "ciudad_con_mas_envios": ciudad_con_mas_envios,
            "cantidad_por_estado": cantidad_por_estado,
        }


# -------------------------
# DEMO / PRUEBA RÁPIDA
# -------------------------
if __name__ == "__main__":
    sistema = SistemaEnviosPaqueteria()

    # Registrar paquetes
    id1 = sistema.registrar_paquete("Ana", "Bogotá", 2.5, "Pendiente")
    id2 = sistema.registrar_paquete("Luis", "Medellín", "5.0", "En tránsito")
    id3 = sistema.registrar_paquete("Marta", "Bogotá", 1.2, "Entregado")
    id4 = sistema.registrar_paquete("Pedro", "Cali", 3.7, "Pendiente")
    id5 = sistema.registrar_paquete("Ana", "Bogotá", 0.8, "Pendiente")

    print("Todos los paquetes:")
    for p in sistema.mostrar_todos():
        # mostramos el estado en forma legible
        estado_legible = ESTADOS_VALIDOS[p["estado"]]
        print({**p, "estado": estado_legible})

    print("\nConsulta por ID:", id2)
    print(sistema.consultar_por_id(id2))

    print("\nActualizar estado del paquete", id1, "a 'En tránsito'")
    sistema.actualizar_estado(id1, "En tránsito")
    print(sistema.consultar_por_id(id1))

    print("\nCancelar envío con ID", id4)
    eliminado = sistema.cancelar_envio(id4)
    print("Cancelado:", eliminado)

    print("\nReporte del día:")
    reporte = sistema.generar_reporte()
    print(reporte)
