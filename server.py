import socket
from threading import Thread
from datetime import datetime
import re

address=("PUT-YOUR-SERVER-IP-HERE",5050)
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(address)
utenti=dict()

def startserver():
    print("Server listening on "+address[0]+"\n")
    s.listen()

    while True:
        conn,addr=s.accept()
        thread=Thread(target=clientmsg,args=(conn,addr),daemon=True)
        thread.start()#utente entra nella conversazione

def clientmsg(conn,addr):
    print(f"ip[{addr[0]}] h[{datetime.now().strftime('%H:%M:%S')}] connesso.")
    try:
        nn=conn.recv(2048).decode("utf-8")
    except:
        print(f"[{addr[0]}] disconnesso.");conn.close();return
    if " " in nn:
        nn=nn.replace(" ","-");conn.send(f"Niente spazi, il tuo nickname: {nn}".encode("utf-8"))
    utenti[addr[0]]=(conn,nn)
    while True:
        try:
            umsg=conn.recv(2048).decode("utf-8")
        except:
            break
        if not umsg or umsg=="quit": break
        if "@" in umsg:
            sendprivmsg(umsg,nn,addr[0]);continue
        sendmsg(umsg,nn)
        
    utenti.pop(addr[0],None)
    conn.close()
    print(f"ip[{addr[0]}] h[{datetime.now().strftime('%H:%M:%S')}] disconnesso.")

def sendmsg(umsg,nn):
    for utente in utenti:
        now=datetime.now().strftime("%H:%M")
        utenti[utente][0].send(f"[{now}] {nn}: {umsg}".encode("utf-8"))
def sendprivmsg(umsg,nn,ipsender):
    e=False
    for word in umsg.split():
        if "@" in word:
            user=word;break
    if len(user)>1:
        for utente in utenti:
            if user[1:]==utenti[utente][1]:
                e=True; now=datetime.now().strftime("%H:%M")
                utenti[utente][0].send(f"[{now}] {nn} -> tu: {umsg}".encode("utf-8"))
                utenti[ipsender][0].send(f"[{now}] tu -> {user[1:]}: {umsg}".encode("utf-8"))
                break
    if e==False:
        utenti[ipsender][0].send("utente non connesso o inesistente.".encode("utf-8"))

startserver()
