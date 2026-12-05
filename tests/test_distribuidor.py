from chatbot_unificado import generar_respuesta

# Test with intencion_previa parameter
r = generar_respuesta('consultar_distribuidor', 'final', localidad='Monterrey', intencion_previa='consultar_distribuidor')
print(f'Monterrey: {r["respuesta"]}')

r = generar_respuesta('consultar_distribuidor', 'final', localidad='Ciudad Inexistente', intencion_previa='consultar_distribuidor')
print(f'Ciudad Inexistente: {r["respuesta"]}')