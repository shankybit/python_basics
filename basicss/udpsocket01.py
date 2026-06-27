from socket import *
import sys
srvr = sys.argv[1]
port = int(sys.argv[2])
csock = socket(AF_INET, SOCK_DGRAM)

srvraddr=(srvr, port)
for i in range(3):
    msg = input("Enter msg: ")
    msg = msg.encode('ascii')
    csock.sendto(msg, srvraddr)
    rcvmsg, ssock = csock.recvfrom(1000)
    rcvmsg = rcvmsg.decode('ascii')
    print(rcvmsg)

csock.close()
