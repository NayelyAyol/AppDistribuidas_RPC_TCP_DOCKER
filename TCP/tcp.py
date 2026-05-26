import socket

cuentas = {}

def procesar(msg):
    partes = msg.strip().split("|")

    if len(partes) == 0:
        return "Mensaje invalido"

    op = partes[0]

    # CREAR CUENTA
    if op == "1":
        if len(partes) < 3:
            return "Faltan datos"

        cedula = partes[1]
        nombre = partes[2]

        if cedula in cuentas:
            return "Cuenta ya existe"

        cuentas[cedula] = {
            "nombre": nombre,
            "saldo": 0,
            "estado": "activo"
        }

        return "Cuenta creada"

    # DEPOSITAR
    if op == "2":
        if len(partes) < 3:
            return "Faltan datos"

        cedula = partes[1]

        try:
            monto = float(partes[2])
        except:
            return "Monto invalido"

        if cedula not in cuentas:
            return "No existe cuenta"

        if cuentas[cedula]["estado"] == "inactivo":
            return "Deposito denegado: La cuenta esta inactiva"

        cuentas[cedula]["saldo"] += monto
        return "Deposito realizado"

    # CONSULTAR
    if op == "3":
        if len(partes) < 2:
            return "Faltan datos"

        cedula = partes[1]

        if cedula not in cuentas:
            return "No existe cuenta"

        return str(cuentas[cedula])

    # LISTAR
    if op == "LISTAR":
        if len(cuentas) == 0:
            return "No hay usuarios registrados"

        return str(cuentas)

    # BUSCAR
    if op == "BUSCAR":
        if len(partes) < 2:
            return "Faltan datos"

        cedula = partes[1]

        if cedula not in cuentas:
            return "No existe cuenta"

        return str(cuentas[cedula])

    # TRANSFERIR
    if op == "TRANSFERIR":
        if len(partes) < 4:
            return "Faltan datos"

        origen = partes[1]
        destino = partes[2]

        try:
            monto = float(partes[3])
        except:
            return "Monto invalido"

        if origen not in cuentas or destino not in cuentas:
            return "Cuenta no existe"

        if cuentas[origen]["estado"] == "inactivo":
            return "Transferencia denegada: La cuenta de origen esta inactiva"
            
        if cuentas[destino]["estado"] == "inactivo":
            return "Transferencia denegada: La cuenta de destino esta inactiva"

        if cuentas[origen]["saldo"] < monto:
            return "Saldo insuficiente"

        cuentas[origen]["saldo"] -= monto
        cuentas[destino]["saldo"] += monto

        return "Transferencia realizada"

    # ESTADO
    if op == "ESTADO":
        if len(partes) < 3:
            return "Faltan datos"

        cedula = partes[1]
        estado = partes[2].lower().strip() # Convertimos a minúsculas para evitar fallos de dedo

        if cedula not in cuentas:
            return "No existe cuenta"

        if estado not in ["activo", "inactivo"]:
            return "Estado invalido. Solo se permite 'activo' o 'inactivo'"

        cuentas[cedula]["estado"] = estado
        return "Estado cambiado"

    return "Opcion invalida"


# SERVIDOR TCP
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

s.bind(("0.0.0.0", 5000))
s.listen()

print("TCP activo en puerto 5000")

while True:
    cliente, addr = s.accept()
    msg = cliente.recv(4096).decode()

    if not msg:
        cliente.close()
        continue

    print("RECIBIDO:", msg)

    resp = procesar(msg)

    cliente.send(resp.encode())
    cliente.close()