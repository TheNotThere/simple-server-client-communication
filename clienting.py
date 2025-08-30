import socket
import threading

class Client():
    def __init__(self):
        self.s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        self.ip = "localhost"
        self.port = 5001
      

    def Connect(self):
        self.s.connect((self.ip,self.port))
    def recieve_message(self):
        while True:

            message = self.s.recv(1024).decode()
            print(message)
    def send_message(self):
        while True:
            sending_message = input("Message: ")
            self.s.send(sending_message.encode())
client = Client()
client.Connect()

threading.Thread(target=client.recieve_message).start()
threading.Thread(target=client.send_message).start()





 