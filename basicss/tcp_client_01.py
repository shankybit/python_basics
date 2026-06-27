from socket import*
import sys
srvr = sys.argv[1]
port = int(sys.argv[2])
srvraddr = (srvr, port)
csock = socket(AF_INET, SOCK_STREAM)
csock.connect(srvraddr)

msg = input('Enter text: ')
while (msg.lower() != 'exit'):
    csock.send(msg.encode('ascii'))
    rmsg1 = csock.recv(2)
    rmsg2 = csock.recv(1000)
    rcvmsg = rmsg1 + rmsg2
    print(rcvmsg.decode('ascii'))
    msg = input('Enter text: ')

csock.close()
