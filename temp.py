# !python api.py > flask.log 2>&1 &
# ResNet50 tarda unos segundos en descargarse y cargarse: esperamos a que /health responda
# import time, requests
# for _ in range(60):
#     try:
#         print(requests.get("http://localhost:5000/").json()); break
#     except requests.exceptions.ConnectionError:
#         time.sleep(2)


import requests
r = requests.post("http://localhost:5000/chat", json={"mensaje": "hola", "usuario_tipo": "final"})
print(r.status_code, r.json())