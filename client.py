import socket
import json
import time
import random

HOST = "127.0.0.1"
PORT = 6000

ISIM = "Ali"

sock = socket.socket()
sock.connect((HOST, PORT))
print(f"[CLIENT] Bağlandı!")

mesajlar = ["günaydın", "naber", "iyi günler", "iyi akşamlar", "görüşürüz"]

for i in range(10):
    metin = random.choice(mesajlar)
    veri = {"isim": ISIM, "mesaj": metin, "sayi": i + 1}
    sock.sendall((json.dumps(veri) + "\n").encode())
    print(f"[CLIENT] Gönderildi → {metin}")
    time.sleep(2)

sock.close()
print("[CLIENT] Bitti.")