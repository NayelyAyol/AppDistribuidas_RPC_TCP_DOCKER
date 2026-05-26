FROM python:3.10
WORKDIR /app
COPY GRPC/ .
RUN pip install grpcio grpcio-tools
CMD ["python", "grpc_server.py"]