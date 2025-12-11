from collections import Counter

TIPOS_ENTRADA_VALIDOS = {"GENERAL", "PREFERENCIAL", "INVITADO"}


def validar_no_vacio(texto: str, campo: str) -> str:
    if texto is None:
        raise ValueError(f"El campo '{campo}' no puede ser None.")
    texto = texto.strip()
    if not texto:
        raise ValueError(f"El campo '{campo}' no puede estar vacío.")
    return texto


def normalizar_tipo_entrada(tipo: str) -> str:
    if tipo is None:
        raise ValueError("El tipo de entrada no puede ser None.")
    t = tipo.strip().upper()
    if t not in TIPOS_ENTRADA_VALIDOS:
        raise ValueError("Tipo de entrada inválido. Use: General, Preferencial o Invitado.")
    # Devolvemos una versión “bonita” para mostrar
    if t == "GENERAL":
        return "General"
    if t == "PREFERENCIAL":
        return "Preferencial"
    if t == "INVITADO":
        return "Invitado"


def main():
    asistentes = []

    print("=== Registro de asistentes al auditorio SENA ===")
    print("Escriba 'FIN' como nombre para terminar el registro.\n")

    # 1 y 3. Registrar asistentes hasta que nombre sea FIN
    while True:
        nombre = input("Nombre completo (o 'FIN' para terminar): ").strip()

        # Finalizar registro
        if nombre.upper() == "FIN":
            print("\nRegistro finalizado.\n")
            break

        # Validar nombre
        try:
            nombre = validar_no_vacio(nombre, "nombre")
        except ValueError as e:
            print("Error:", e)
            print("Vuelva a ingresar los datos de este asistente.\n")
            continue

        programa = input("Programa de formación: ").strip()
        try:
            programa = validar_no_vacio(programa, "programa de formación")
        except ValueError as e:
            print("Error:", e)
            print("Vuelva a ingresar los datos de este asistente.\n")
            continue

        tipo_entrada = input("Tipo de entrada (General / Preferencial / Invitado): ").strip()
        try:
            tipo_entrada = normalizar_tipo_entrada(tipo_entrada)
        except ValueError as e:
            print("Error:", e)
            print("Vuelva a ingresar los datos de este asistente.\n")
            continue

        # Si todo es válido, guardamos el asistente
        asistentes.append(
            {
                "nombre": nombre,
                "programa": programa,
                "tipo": tipo_entrada,
            }
        )
        print("Asistente registrado correctamente.\n")

    # 4. Reportes finales
    print("=== REPORTES FINALES ===")

    if not asistentes:
        print("No se registraron asistentes.")
        return

    # Total de asistentes
    total = len(asistentes)
    print(f"Total de asistentes: {total}")

    # Nombre del primer y último asistente
    primero = asistentes[0]["nombre"]
    ultimo = asistentes[-1]["nombre"]
    print(f"Primer asistente: {primero}")
    print(f"Último asistente: {ultimo}")

    # Listado alfabético de todos los nombres
    nombres_ordenados = sorted(a["nombre"] for a in asistentes)
    print("\nListado alfabético de asistentes:")
    for n in nombres_ordenados:
        print(" -", n)

    # Cantidad de asistentes por tipo de entrada
    conteo_tipo = Counter(a["tipo"] for a in asistentes)
    print("\nCantidad de asistentes por tipo de entrada:")
    for tipo in ["General", "Preferencial", "Invitado"]:
        print(f" {tipo}: {conteo_tipo.get(tipo, 0)}")

    # Programa con mayor cantidad de asistentes
    conteo_programas = Counter(a["programa"] for a in asistentes)
    max_cant = max(conteo_programas.values())
    programas_top = [p for p, c in conteo_programas.items() if c == max_cant]

    if len(programas_top) == 1:
        print("\nPrograma con mayor cantidad de asistentes:", programas_top[0])
    else:
        print("\nProgramas con mayor cantidad de asistentes (empate):")
        for p in sorted(programas_top):
            print(" -", p)


if __name__ == "__main__":
    main()
