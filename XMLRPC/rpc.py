from xmlrpc.server import SimpleXMLRPCServer
import socket

def enviar(msg):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("tcp", 5000))
    s.send(msg.encode())
    data = s.recv(4096).decode()
    s.close()
    return data


def listar_cuentas():
    return enviar("LISTAR")

def buscar(cedula):
    return enviar("BUSCAR|" + cedula)

def cuentas_activas():
    data = enviar("LISTAR")
    return data


server = SimpleXMLRPCServer(("0.0.0.0", 8000))
server.register_function(listar_cuentas)
server.register_function(buscar)
server.register_function(cuentas_activas)

print("RPC activo")
server.serve_forever()