import socket

HOST = "127.0.0.1"
PORT = 8000


def solicitar_horario() -> None:
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        cliente.connect((HOST, PORT))
        cliente.sendall("HORARIO".encode("utf-8"))
        resposta = cliente.recv(1024).decode("utf-8")
        print(f"[+] Horário recebido do servidor: {resposta}")
    except Exception as erro:
        print(f"[-] Erro na comunicação: {erro}")
    finally:
        cliente.close()
        print("[*] Cliente encerrado.")


if __name__ == "__main__":
    solicitar_horario()