#  REGISTROS BME680


mapa_bme680 = {
    "0x60": {"status": True,  "calib_val": 12, "limit": 100},
    "0x61": {"status": True,  "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90}
}

# Descripciones de cada registro
descripciones = {
    "0x60": "Configuración de Filtro",
    "0x61": "Control de Gas",
    "0x62": "Datos de Humedad"
}


#  FUNCIONES DE CONSULTA SEGURA


def buscar_por_direccion(addr_hex):
    """Consulta segura usando .get() para evitar errores."""
    return mapa_bme680.get(addr_hex)


#  PROGRAMA PRINCIPAL


def main():
    contador = 0
    limite_consultas = 5  # evita desbordamientos

    while contador < limite_consultas:
        print("\n--- CONSULTA DE REGISTROS BME680 ---")
        print("Ingrese la dirección hexadecimal del registro:")
        print(" 0x60 (Configuración de Filtro)")
        print(" 0x61 (Control de Gas)")
        print(" 0x62 (Datos de Humedad)")
        print("Escriba 'salir' para terminar.")

        direccion = input(">> ").strip().lower()

        if direccion == "salir":
            print("Fin de la consulta.")
            break

        resultado = buscar_por_direccion(direccion)

        if resultado:
            print("\nRegistro encontrado:")
            print("Descripción:", descripciones.get(direccion, "Sin descripción"))
            print("Datos:", resultado)
        else:
            print("\n Dirección no válida o no existe en el mapa.")

        contador += 1

    print("\n Se alcanzó el límite de consultas.")


#  EJECUCIÓN DEL PROGRAMA


if __name__ == "__main__":
    main()

