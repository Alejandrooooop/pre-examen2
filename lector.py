from dotenv import load_dotenv
import os

load_dotenv()

app = os.getenv("APP_NAME", "sin nombre")
version = os.getenv("APP_VERSION", "1.0")
debug = os.getenv("DEBUG", "False")


def mostrar_config(app, version, debug):
    if debug == "True":
        print(f"[DEBUG] App: {app} v{version}")
    else:
        print(f"App: {app} v{version}")
    return {"app": app, "version": version, "debug": debug}


# NUEVA FUNCIÓN
def calcular(a, b, operacion):
    if operacion == "suma":
        return a + b
    elif operacion == "resta":
        return a - b
    elif operacion == "multiplicacion":
        return a * b
    elif operacion == "division":
        if b == 0:
            return "Error: división por cero"
        return a / b
    else:
        return "Operación no válida"


config = mostrar_config(app, version, debug)
print(f"Configuración cargada: {len(config)} variables")

# Ejemplo de uso de la función calcular
resultado = calcular(10, 5, "suma")
print("Resultado cálculo:", resultado)
