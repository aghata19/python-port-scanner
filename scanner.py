import socket
import sys
from datetime import datetime

# Configuração do Alvo
target_host = input("Digite o IP ou Host para escanear (Ex: 127.0.0.1): ")

# Lista de portas comuns para testar (HTTP, SSH, FTP, Telnet, HTTPS, RDP)
ports_to_scan = [21, 22, 23, 80, 443, 3389]

print("-" * 50)
print(f"Escaneando o alvo: {target_host}")
print(f"Início do escaneamento: {str(datetime.now())}")
print("-" * 50)

try:
    for port in ports_to_scan:
        # Cria um socket IPv4 (AF_INET) usando o protocolo TCP (SOCK_STREAM)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Define um tempo limite de 1.5 segundos para não travar em portas fechadas
        s.settimeout(1.5)
        
        # Tenta a conexão com o IP e a Porta
        result = s.connect_ex((target_host, port))
        
        if result == 0:
            print(f"[+] Porta {port}: ABERTA")
            
            # Tenta o "Banner Grabbing" (capturar a versão do serviço)
            try:
                # Envia uma requisição genérica para forçar o serviço a responder
                s.send(b"Hello\r\n")
                banner = s.recv(1024).decode().strip()
                if banner:
                    print(f"    --> Banner detectado: {banner}")
            except:
                # Se o serviço não responder com um banner visível, apenas continua
                print("    --> Banner: Não foi possível capturar.")
        
        # Fecha a conexão do socket
        s.close()

except KeyboardInterrupt:
    print("\n[-] Escaneamento interrompido pelo usuário.")
    sys.exit()

except socket.gaierror:
    print("\n[-] O Host não pôde ser resolvido.")
    sys.exit()

except socket.error:
    print("\n[-] Não foi possível conectar ao servidor.")
    sys.exit()

print("-" * 50)
print("Escaneamento finalizado com sucesso!")