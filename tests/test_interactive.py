import sys
import io
sys.path.insert(0, r"G:\Mi unidad\Maestria\Modulo2 - Desarrollo de aplicaciones con inteligencia artificial\Proyecto\Entrega Final")

from chatbot_unificado import iniciar_chatbot, generar_respuesta, detectar_intencion, normalizar_texto

# Simular una sesion de chat completa
def simular_sesion():
    print("=== SIMULACION DE SESION COMPLETA ===\n")

    # Test 1: Usuario final - flujo basico
    print("--- TEST 1: Usuario Final - Flujo Basico ---")
    inputs = ["final", "hola", "cual es el horario", "quiero ver catalogo", "mi bomba tiene garantia", "gracias", "salir"]

    for i, inp in enumerate(inputs):
        if i == 0:
            print(f"Seleccion usuario: {inp}")
        elif i == len(inputs) - 1:
            print(f"Usuario: {inp}")
            print("Chatbot: Gracias por comunicarte con Grundfos Service and Solutions. ¡Hasta pronto!")
        else:
            print(f"Usuario: {inp}")
            if inp == "hola":
                r = generar_respuesta(inp, "final")
            elif inp == "cual es el horario":
                r = generar_respuesta(inp, "final")
            elif inp == "quiero ver catalogo":
                r = generar_respuesta(inp, "final")
            elif inp == "mi bomba tiene garantia":
                r = generar_respuesta(inp, "final")
            elif inp == "gracias":
                r = generar_respuesta(inp, "final")
            print(f"Chatbot: {r['respuesta']}")
        print()

    # Test 2: Distribuidor - consultar garantia con datecode
    print("--- TEST 2: Distribuidor - Garantia con Datecode ---")
    inputs = ["distribuidor", "mi bomba tiene garantia", "2023-01-15", "salir"]

    for i, inp in enumerate(inputs):
        if i == 0:
            print(f"Seleccion usuario: {inp}")
        elif i == len(inputs) - 1:
            print(f"Usuario: {inp}")
            print("Chatbot: Gracias por comunicarte con Grundfos Service and Solutions. ¡Hasta pronto!")
        elif i == 2:  # datecode
            print(f"Usuario: {inp} (datecode)")
            r = generar_respuesta("consultar_garantia", "distribuidor", datecode=inp)
            print(f"Chatbot: {r['respuesta']}")
        else:
            print(f"Usuario: {inp}")
            r = generar_respuesta(inp, "distribuidor")
            print(f"Chatbot: {r['respuesta']}")
        print()

    # Test 3: Usuario final - distribuidor cercano
    print("--- TEST 3: Usuario Final - Distribuidor Cercano ---")
    inputs = ["final", "distribuidor en Monterrey", "Monterrey", "salir"]

    for i, inp in enumerate(inputs):
        if i == 0:
            print(f"Seleccion usuario: {inp}")
        elif i == len(inputs) - 1:
            print(f"Usuario: {inp}")
            print("Chatbot: Gracias por comunicarte con Grundfos Service and Solutions. ¡Hasta pronto!")
        elif i == 2:  # localidad
            print(f"Usuario: {inp} (localidad)")
            r = generar_respuesta("consultar_distribuidor", "final", localidad=inp)
            print(f"Chatbot: {r['respuesta']}")
        else:
            print(f"Usuario: {inp}")
            r = generar_respuesta(inp, "final")
            print(f"Chatbot: {r['respuesta']}")
        print()

    # Test 4: Clasificacion de imagen
    print("--- TEST 4: Clasificacion de Imagen ---")
    from chatbot_unificado import CLASIFICADOR_DISPONIBLE
    if CLASIFICADOR_DISPONIBLE:
        print("Clasificador visual: DISPONIBLE")
        r = generar_respuesta("clasificar imagen de bomba", "final")
        print(f"Chatbot: {r['respuesta']}")

        # Simular clasificacion real
        from clasificador_visual import clasificar_placa
        import os
        test_dir = r'imgs\test\tabliczka-znamionowa'
        files = os.listdir(test_dir)
        if files:
            test_file = os.path.join(test_dir, files[0])
            print(f"\nClasificando imagen real: {test_file}")
            clase, confianza = clasificar_placa(test_file)
            print(f"Resultado: {clase} (Confianza: {round(confianza * 100, 2)}%)")
    else:
        print("Clasificador visual: NO DISPONIBLE")
    print()

    print("=== TODOS LOS TESTS DE SIMULACION COMPLETADOS ===")

if __name__ == "__main__":
    simular_sesion()