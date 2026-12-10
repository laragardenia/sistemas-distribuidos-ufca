import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 8000

def tratar_cliente(conn: socket.socket, addr: tuple) -> None:
    """Atende um cliente em thread dedicada e envia o horário atual."""
    print(f"[+] Conexão estabelecida com {addr}")
    try:
        requisicao = conn.recv(1024).decode("utf-8")
        if requisicao:
            horario_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            print(f"[*] Enviando horário ({horario_atual}) para {addr}")
            conn.sendall(horario_atual.encode("utf-8"))
    except Exception as erro:
        print(f"[-] Erro ao atender {addr}: {erro}")
    finally:
        conn.close()
        print(f"[-] Conexão com {addr} encerrada.")


def iniciar_servidor() -> None:
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()
    print(f"[*] Servidor de Horário multithread escutando em {HOST}:{PORT}...")

    try:
        while True:
            conn, addr = servidor.accept()
            thread = threading.Thread(target=tratar_cliente, args=(conn, addr), daemon=True)
            thread.start()
    except KeyboardInterrupt:
        print("\n[*] Servidor encerrado.")
    finally:
        servidor.close()


if __name__ == "__main__":
    iniciar_servidor()