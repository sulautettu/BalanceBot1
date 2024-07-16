# call programm with python -i udpsend.py
# 
import socket

UDP_IP = "10.128.0.255"
UDP_PORT = 2320


interfaces = socket.getaddrinfo(host=socket.gethostname(), port=None, family=socket.AF_INET)
allips = [ip[-1][0] for ip in interfaces]



while True:
  strCmd = input("Enter command: ")
  for ip in allips:
    print("Sending to:", ip)
    sock = socket.socket(socket.AF_INET, # Internet
                     socket.SOCK_DGRAM) # UDP
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    sock.bind((ip,0))
    sock.sendto(str.encode(strCmd), ("255.255.255.255", UDP_PORT))
    try:
      msg = sock.recv(64);
      print(msg)
    except:
      print("No return message")


