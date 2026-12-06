# =====================================================================
# SISTEMA CONTROL DE CALIDAD E HISTORIAL - UNIFICADO PEP 8
# =====================================================================


# --- FASE 2: CONTROL DE CAUDAL ---
def controlar_caudal():
    """Simula el control de caudal para destiladora de bioetanol."""
    caudal = 10.5
    contador_turbulencia = 0
    for ciclo in range(50):
        print(f"Iteración {ciclo + 1} | Caudal actual: {caudal:.2f} L/min")
        if caudal > 25:
            contador_turbulencia += 1
        else:
            contador_turbulencia = 0

        if contador_turbulencia >= 3:
            print(
                "VALIDACIÓN: Lote descartado por "
                "turbulencia sostenida (>25 L/min)"
            )
            break

        if caudal < 12:
            print("Ajuste: Abriendo electroválvula (+1.5 L/min)")
            caudal += 1.5
        elif 12 <= caudal <= 18:
            print("Ajuste: Caudal en zona óptima (sin cambios)")
        elif 18 < caudal <= 25:
            print("Ajuste: Cerrando compuerta por exceso (-2.0 L/min)")
            caudal -= 2.0


# --- FASE 3: REGISTROS BME680 ---
MAPA_BME680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}

DESCRIPCIONES = {
    "0x60": "Configuración de Filtro",
    "0x61": "Control de Gas",
    "0x62": "Datos de Humedad",
}


def buscar_por_direccion(addr_hex):
    """Consulta segura usando .get() para evitar excepciones."""
    return MAPA_BME680.get(addr_hex)


def ejecutar_consultas():
    """Bucle principal de control para consultas de sensores."""
    contador = 0
    limite_consultas = 5
    while contador < limite_consultas:
        print("\n--- CONSULTA DE REGISTROS BME680 ---")
        print("Ingrese la dirección hexadecimal:")
        print(" 0x60 (Filtro) | 0x61 (Gas) | 0x62 (Humedad)")
        print("Escriba 'salir' para terminar.")
        direccion = input(">> ").strip().lower()
        if direccion == "salir":
            print("Fin de la consulta.")
            break
        resultado = buscar_por_direccion(direccion)
        if resultado:
            print("\nRegistro encontrado:")
            desc = DESCRIPCIONES.get(direccion, "Sin descripción")
            print("Descripción:", desc)
            print("Datos:", resultado)
        else:
            print("\nDirección no válida o inexistente.")
        contador += 1


# --- FASE 4: HISTORIAL DE CORRIENTE ---
HISTORIAL_CORRIENTE = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
LECTURAS_UNICAS = set(HISTORIAL_CORRIENTE)


def buscar_valor_critico(valor):
    """Verifica si existe una lectura crítica en el historial."""
    existe = valor in LECTURAS_UNICAS
    if existe and valor > 25.0:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA EN LA "
            "SUBESTACIÓN: EL VALOR SUPERA LOS LÍMITES"
        )
    return existe


if __name__ == "__main__":
    controlar_caudal()
    ejecutar_consultas()
    buscar_valor_critico(30.2)
    