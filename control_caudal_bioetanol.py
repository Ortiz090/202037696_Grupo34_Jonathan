# Control de caudal para destiladora de bioetanol
# Escenario 4 – Flujómetro electromagnético

caudal = 10.5   # Valor inicial de ejemplo (puede ajustarse según el caso)
contador_turbulencia = 0  # Para verificar condición sostenida >25 L/min

for ciclo in range(50):

    print(f"Iteración {ciclo+1} | Caudal actual: {caudal:.2f} L/min")

    # --- Condición crítica: turbulencia destructiva sostenida ---
    if caudal > 25:
        contador_turbulencia += 1
    else:
        contador_turbulencia = 0

    # Si supera 25 L/min durante 3 ciclos consecutivos → descartar lote
    if contador_turbulencia >= 3:
        print("VALIDACIÓN: Lote descartado por turbulencia sostenida (>25 L/min)")
        break

    # --- Caudal bajo ---
    if caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada (+1.5 L/min)")
        caudal += 1.5

    # --- Zona óptima ---
    elif 12 <= caudal <= 18:
        print("Ajuste: Caudal en zona óptima (sin cambios)")
        # No se modifica el caudal porque el datasheet indica estabilidad

    # --- Caudal alto moderado ---
    elif caudal > 18 and caudal <= 25:
        print("Ajuste: Cerrando compuerta por exceso de flujo (-2.0 L/min)")
        caudal -= 2.0
