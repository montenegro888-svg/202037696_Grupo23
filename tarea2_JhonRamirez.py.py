mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

intentos = 3

while intentos > 0:

    consulta = input(
        "Ingrese una dirección hexadecimal (0x10, 0x11, 0x15):0x99"
    )

    registro = mppt_phocos.get(consulta)

    if registro:
        print("\nRegistro encontrado:")
        print("Hardware Source:", registro.get("hardware_source"))
        print("Max Safe Value:", registro.get("max_safe_value"))
        print("System Flag:", registro.get("system_flag"))
        break

    else:
        intentos -= 1
        print("Registro no encontrado.")
        print("Intentos restantes:", intentos)

print("Fin del programa.")