def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def procesar_sesiones(sesiones):
    resultados = []

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        resultados.append([id_cliente, clasificacion])

    return resultados

def mostrar_informe(resultados):
    print("INFORME DE COMPROMISO DE CLIENTES")
    print("---------------------------------")

    for resultado in resultados:
        id_cliente = resultado[0]
        clasificacion = resultado[1]

        print(f"Cliente {id_cliente}: Compromiso {clasificacion}")

def main():
    sesiones_prueba = [
        [1, 200, 10],
        [2, 40, 5],
        [3, 100, 6]
    ]

    print("PRUEBA CON DATOS SIMPLES")
    resultados_prueba = procesar_sesiones(sesiones_prueba)
    mostrar_informe(resultados_prueba)

    print("\n")

    sesiones = [
        [101, 200, 10],
        [102, 45, 5],
        [103, 120, 6],
        [104, 300, 12],
        [105, 80, 2]
    ]

    print("PRUEBA CON DATOS COMPLETOS")
    resultados = procesar_sesiones(sesiones)
    mostrar_informe(resultados)

main()