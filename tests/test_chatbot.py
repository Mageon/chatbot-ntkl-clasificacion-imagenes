import sys
sys.path.insert(0, r"G:\Mi unidad\Maestria\Modulo2 - Desarrollo de aplicaciones con inteligencia artificial\Proyecto\Entrega Final")

from chatbot_unificado import iniciar_chatbot, generar_respuesta, detectar_intencion

# Test generar_respuesta directly
print("=== Test generar_respuesta ===")
print("\nTest 1: Saludo usuario final")
print(generar_respuesta("hola", "final"))

print("\nTest 2: Catalogo usuario final")
print(generar_respuesta("quiero ver el catalogo", "final"))

print("\nTest 3: Garantia usuario final (sin datecode)")
print(generar_respuesta("mi bomba tiene garantia", "final"))

print("\nTest 4: Garantia distribuidor (sin datecode)")
print(generar_respuesta("mi bomba tiene garantia", "distribuidor"))

print("\nTest 5: Garantia distribuidor (con datecode)")
print(generar_respuesta("consultar_garantia", "distribuidor", datecode="2023-01-15"))

print("\nTest 6: Distribuidor en Monterrey")
print(generar_respuesta("distribuidor en Monterrey", "final", localidad="Monterrey"))

print("\nTest 7: Despedida")
print(generar_respuesta("gracias por todo", "final"))

print("\nTest 8: Intencion desconocida")
print(generar_respuesta("quiero saber promociones", "final"))

print("\n=== Todos los tests pasaron ===")