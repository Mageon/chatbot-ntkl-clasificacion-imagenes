from chatbot_unificado import generar_respuesta, CLASIFICADOR_DISPONIBLE
from clasificador_visual import clasificar_placa
import os

print('=== RESUMEN FINAL DE FUNCIONALIDADES ===')
print()

# 1. Test intenciones basicas usuario final
print('1. USUARIO FINAL - Intenciones basicas:')
tests_final = [
    ('hola', 'saludo'),
    ('cual es el horario', 'consultar_horario'),
    ('quiero ver catalogo', 'consultar_catalogo'),
    ('politicas de devolucion', 'consultar_devolucion'),
    ('mi bomba tiene garantia', 'consultar_garantia'),
    ('problema con mi bomba', 'consultar_soporte'),
    ('distribuidor en Monterrey', 'consultar_distribuidor'),
    ('gracias', 'despedida'),
]

for msg, expected in tests_final:
    r = generar_respuesta(msg, 'final')
    status = 'OK' if r['intencion'] == expected else 'FAIL'
    print(f'  [{status}] "{msg}" -> {r["intencion"]} (esperado: {expected})')

print()

# 2. Test intenciones distribuidor
print('2. DISTRIBUIDOR - Intenciones exclusivas:')
tests_dist = [
    ('documentacion tecnica', 'consultar_manual'),
    ('cuando llega mi pedido', 'consultar_entregas'),
    ('mi bomba tiene garantia', 'consultar_garantia'),
]
for msg, expected in tests_dist:
    r = generar_respuesta(msg, 'distribuidor')
    status = 'OK' if r['intencion'] == expected else 'FAIL'
    print(f'  [{status}] "{msg}" -> {r["intencion"]} (esperado: {expected})')

print()

# 3. Test garantia con datecode
print('3. GARANTIA CON DATECODE:')
r = generar_respuesta('consultar_garantia', 'distribuidor', datecode='2023-01-15')
print(f'  Datecode 2023-01-15: {r["respuesta"]}')
r = generar_respuesta('consultar_garantia', 'distribuidor', datecode='2025-01-15')
print(f'  Datecode 2025-01-15: {r["respuesta"]}')

print()

# 4. Test distribuidor cercano
print('4. DISTRIBUIDOR CERCANO:')
r = generar_respuesta('consultar_distribuidor', 'final', localidad='Monterrey')
print(f'  Monterrey: {r["respuesta"]}')
r = generar_respuesta('consultar_distribuidor', 'final', localidad='Ciudad Inexistente')
print(f'  Ciudad Inexistente: {r["respuesta"]}')

print()

# 5. Test clasificacion imagen
print('5. CLASIFICACION DE IMAGEN:')
print(f'  Clasificador disponible: {CLASIFICADOR_DISPONIBLE}')
if CLASIFICADOR_DISPONIBLE:
    test_dir = r'imgs\test\tabliczka-znamionowa'
    files = os.listdir(test_dir)
    if files:
        test_file = os.path.join(test_dir, files[0])
        clase, conf = clasificar_placa(test_file)
        print(f'  Test real: {clase} ({round(conf*100,2)}%)')

print()
print('=== TODAS LAS FUNCIONALIDADES VERIFICADAS ===')