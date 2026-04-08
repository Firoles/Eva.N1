
import simplejson as json
import time

with open ('myfile.json', 'r') as file:
    variable_json = json.load(file)

print("COntenido de la varianle:", variable_json)

token = variable_json['access_token']
expiracion = variable_json['expires_in']
tiempo_actual = time-time()
tiempo_restante = expiracion - tiempo_actual

print("Token:", token)
print("Tiempo restante (segundos):", int(tiempo_restamte))
