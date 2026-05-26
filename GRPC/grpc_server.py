import grpc
from concurrent import futures
import banco_pb2
import banco_pb2_grpc
import socket


def tcp(msg):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("tcp", 5000))
    s.send(msg.encode())
    r = s.recv(4096).decode()
    s.close()
    return r


class Banco(banco_pb2_grpc.BancoServicer):

    def Transferir(self, request, context):
        msg = f"TRANSFERIR|{request.origen}|{request.destino}|{request.monto}"
        return banco_pb2.Respuesta(mensaje=tcp(msg))

    def CambiarEstado(self, request, context):
        msg = f"ESTADO|{request.cedula}|{request.estado}"
        return banco_pb2.Respuesta(mensaje=tcp(msg))


server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
banco_pb2_grpc.add_BancoServicer_to_server(Banco(), server)

server.add_insecure_port("0.0.0.0:8000")
server.start()

print("gRPC activo")
server.wait_for_termination()