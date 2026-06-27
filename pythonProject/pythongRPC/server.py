import grpc
from concurrent import futures
import time

# import generated class
import main_pb2
import main_pb2_grpc

# import the original main.py
import main

class MainService(main_pb2_grpc.MainService):
    #calculator.square_root is exposed here
    #the request and response are of the data type
    #main_pb2.Number
    def SquareRoot(self, request, cintext):
        response = main_pb2.Number()
        response.value = main.square_root(request.value)
        return response

server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

# use the generated function `add MainServicer_to_server`
# to add the defined class to the server
main_pb2_grpc.add_MainServicer_to_server(
    MainService(), server
)

# listen to port 50051
print('Starting server. Listening on port 50051.')
server.add_insecure_port('[::]:50051')
server.start()

# since server.start() will not block,
# a sleep-loop is added to keep alive
try:
    while True:
        time.sleep(86400)
except KeyboardInterrupt:
    server.stop()