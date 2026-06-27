import grpc

# import the generated classes
import main_pb2
import main_pb2_grpc

# open a grpc channel
channel = grpc.insecure_channel('localhost:50051')

# create a valid request message
number = main_pb2.Number(value=16)

stub = main_pb2_grpc.MainStub(channel)

# make the call
response = stub.SquareRoot(number)

# get the Results
print(response.value)
