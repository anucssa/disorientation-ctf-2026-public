#Courtesy to https://stackoverflow.com/questions/54408940/how-to-write-a-python-echo-server-that-doesnt-disconnect-after-first-echo
import socket 
import re
import subprocess as sp

HOST = '0.0.0.0'
PORT = 5558

def handle(s):
    currSplit = re.split('\\s+', s)
    
    if len(currSplit) < 2:
        return "Invalid Command\n"
    if currSplit[0].lower() != "load":
        return "Invalid Command\n"
    result = sp.run(
        ["./app", currSplit[1]],
        capture_output=True,
        text=True 
    )
    return result.stdout

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    while True:
        conn, addr = s.accept()
        with conn:
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                
                res = handle(data.decode())
                conn.sendall(res.encode())