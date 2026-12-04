def verificar_presion(presion_gas):
    presion = presion_gas
    for _ in range(10):
        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente.Abortar.")
            break
        if presion < 2.0:
            print("Accion: Inyectando presion a la red.")
            presion += 0.5
        elif 2.0 <= presion <= 4.5:
            print("Accion: flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Accion: purga de emergencia abierta")
            presion -= 0.8


verificar_presion(3.0)
verificar_presion(6.0)
