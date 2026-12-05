# Historial de lecturas de corriente
historial_corriente = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000

# Conversión a conjunto para acelerar las búsquedas
lecturas_unicas = set(historial_corriente)

def buscar_valor_critico(valor):
    """
    Verifica si existe una lectura crítica en el historial.
    """
    existe = valor in lecturas_unicas

    if existe and valor > 25.0:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA EN LA "
            "SUBESTACIÓN: EL VALOR SUPERA LOS LÍMITES"
        )

    return existe

%%timeit
buscar_valor_critico(30.2)