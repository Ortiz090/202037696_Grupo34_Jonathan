# 202037696_Grupo34_Jonathan

## Descripción
Repositorio desarrollado para la **Tarea 5** del curso **Lenguajes Interpretados (202037696)** de la Universidad Nacional Abierta y a Distancia (UNAD).

Contiene la consolidación en un único sistema modular (`sistema_unificado.py`) de los desarrollos realizados durante las fases previas, orientados a la automatización de procesos industriales, consulta segura de registros de sensores y optimización algorítmica de CPU en Python bajo el estándar **PEP 8**.

## Arquitectura del Sistema (`sistema_unificado.py`)

El software integra las tres soluciones en funciones independientes ejecutadas desde un bloque principal (`if __name__ == "__main__":`):

* **Fase 2 – Simulación de Lógica de Control (`controlar_caudal`):** Sistema de control de caudal para una destiladora de bioetanol mediante flujómetro electromagnético, validando restricciones operativas y descarte preventivo ante turbulencia sostenida (>25 L/min).
* **Fase 3 – Mapeo e Integración de Variables Físicas (`buscar_por_direccion` / `ejecutar_consultas`):** Estructura de diccionarios anidados para representar registros hexadecimales del sensor ambiental BME680 con consulta segura mediante `.get()` para prevenir excepciones `KeyError`.
* **Fase 4 – Optimización y Auditoría de Rendimiento (`buscar_valor_critico`):** Algoritmo de detección de sobrecorriente (>25.0 A) en subestaciones eléctricas optimizado mediante tablas Hash (`set()`), reduciendo la complejidad temporal de $O(N)$ a $O(1)$.

## Tecnologías Utilizadas
* Python 3
* Git y GitHub (Control de versiones)
* Google Colab (Perfilado de tiempos de CPU con `timeit`)

## Estándares Aplicados
* Guía de estilo **PEP 8** (indentación de 4 espacios, nomenclatura `snake_case`, constantes en mayúsculas y límite de 79 caracteres por línea).
* Control de versiones trazable mediante Git Bash.
* Diseño Universal para el Aprendizaje (DUA) orientado a la legibilidad operativa.

## Autor
* **Jonathan Alexis Ortiz Rincón** – Ingeniería Electrónica (UNAD)

## Estado del Proyecto
**Finalizado e integrado** en `sistema_unificado.py` (ejecución autónoma bajo la Regla de Contingencia de Roles de la guía).
