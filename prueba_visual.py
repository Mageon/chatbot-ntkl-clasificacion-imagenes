
from clasificador_visual import clasificar_placa

ruta = "placa_prueba.jpg"

resultado, confianza = clasificar_placa(ruta)

print("Resultado:", resultado)
print("Confianza:", round(confianza * 100, 2), "%")
