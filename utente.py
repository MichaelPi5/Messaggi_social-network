import socket
import os
import threading

address=("PUT-THE-SERVER-IP-HERE",5050)
u=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

try:
    u.connect(address)
except:
    print("Server non attivo, torna più tardi... :(")
    u.close()
    input();exit()

os.system("cls")
print("### MESSAGGI ###\n\n\nBenvenuto su Messaggi...\n\n(scrivi quit per diconnetterti)\n(Scrivi \"@nicknameutente ciao\" per inviare un messaggio privato)\n")

def conversation():
    nn=input("Scrivi il tuo nickname: ")
    u.send(nn.encode("utf-8"))

    print(f"\nCiao {nn} scrivi un messaggio: \n")
    thread=threading.Thread(target=receive,daemon=True)
    thread.start()
    while True:
        global msg
        msg=input(" ")
        u.send(msg.encode("utf-8"))
        if msg=="quit":
            u.close()
            break
    print("Torna presto... :)");input()
    exit()

def receive():
    while True:
        try:
            smsg=u.recv(2048).decode("utf-8")
        except:
            if msg=="quit":
                u.close()
                break
            else:
                u.close()
                print("Impossibile connettersi al server... :(")
                break
        else:
            print("\n"+smsg+"\n")

conversation()
