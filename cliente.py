from xmlrpc.client import ServerProxy
import socket
import grpc
import banco_pb2
import banco_pb2_grpc

rpc = ServerProxy("http://localhost:4003")
channel = grpc.insecure_channel("localhost:4001")
stub = banco_pb2_grpc.BancoStub(channel)

def enviar_tcp_directo(mensaje):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(("localhost", 4002))
        s.send(mensaje.encode())
        respuesta = s.recv(4096).decode()
        s.close()
        return respuesta
    except Exception as e:
        return f"Error de conexión TCP: {e}"

while True:
    print("\nBANCO")
    print("1 crear")
    print("2 depositar")
    print("3 consultar")
    print("4 listar rpc")
    print("5 transferir")
    print("6 estado")
    print("7 salir")

    op = input("opcion: ")

    if op == "1":
        c = input("cedula: ")
        n = input("nombre: ")
        # Ahora usamos la función que abre y cierra el socket limpiamente
        res = enviar_tcp_directo(f"1|{c}|{n}")
        print(res)

    elif op == "2":
        c = input("cedula: ")
        m = input("monto: ")
        res = enviar_tcp_directo(f"2|{c}|{m}")
        print(res)

    elif op == "3":
        c = input("cedula: ")
        res = enviar_tcp_directo(f"3|{c}")
        print(res)

    elif op == "4":
        try:
            print(rpc.listar_cuentas())
        except Exception as e:
            print(f"Error en XMLRPC: {e}")

    elif op == "5":
        o = input("origen: ")
        d = input("destino: ")
        m = input("monto: ")
        try:
            r = stub.Transferir(banco_pb2.TransferenciaRequest(origen=o, destino=d, monto=float(m)))
            print(r.mensaje)
        except Exception as e:
            print(f"Error en gRPC: {e}")

    elif op == "6":
        c = input("cedula: ")
        e = input("estado: ")
        try:
            r = stub.CambiarEstado(banco_pb2.EstadoRequest(cedula=c, estado=e))
            print(r.mensaje)
        except Exception as e:
            print(f"Error en gRPC: {e}")

    elif op == "7":
        break