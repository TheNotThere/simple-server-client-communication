import socket
import threading


clients = []
class Server():
    def __init__(self):
        self.s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        self.ip = "localhost"
        self.port = 5001
        self.s.bind((self.ip,self.port))
        self.s.listen()
        self.s.setblocking(0)
  

    def accepting(self):
        global clients
        while True:
            try:
                    
                c,addr = self.s.accept()
                print(f"client")
                clients.append(c)
            except:
                continue

    def broadcast(self,message):
        global clients 
        for c in clients:
            try:
                c.send(message.encode())
                print(message.encode())
            except:
                clients.remove(c)
                print("Lost Client",c)
                continue
    def chatting(self):
        global clients
        
        while True:
            if len(clients) >0:
                for c in clients:
                    try:
                        message = c.recv(1024).decode()
                        if message:
                            print(message)
                            self.broadcast(message)
                    except:
                        continue


server = Server()
threading.Thread(target=server.accepting).start()
threading.Thread(target=server.chatting).start()



