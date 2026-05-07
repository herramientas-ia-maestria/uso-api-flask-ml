"""
"""
import requests

def uso_api(frase):
    url = f"http://127.0.0.1:5000/predict/{frase}"
    r = requests.get(url)
    print(r.json())


def clasificar():
    archivo = open("data/frases_200_unicas.csv", "r")
    lineas = archivo.readlines()
    lineas = [s.replace("\n", "") for s in lineas]
    for l in lineas:
        uso_api(l)

if __name__ == "__main__":
    clasificar()
