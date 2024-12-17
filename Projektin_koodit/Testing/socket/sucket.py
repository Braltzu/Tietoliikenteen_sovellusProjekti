import socket

def tcp_client(server_ip, port, group_id):
    try:
        # Luo socket-objekti
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Yhdistä palvelimeen
        print(f"Yhdistetään palvelimeen {server_ip}:{port}...")
        client_socket.connect((server_ip, port))
        print("Yhdistetty palvelimeen.")
        
        # Lähetä groupid
        print(f"Lähetetään groupid: {group_id}")
        client_socket.sendall(group_id.encode('utf-8'))
        
        # Vastaanota palvelimen tiedot
        data = client_socket.recv(1024).decode('utf-8')
        print(f"Palvelimelta saatu vastaus: {data}")
        
    except Exception as e:
        print(f"Virhe: {e}")
    finally:
        # Sulje yhteys
        client_socket.close()
        print("Yhteys suljettu.")

if __name__ == "__main__":
    # Määritä palvelimen IP, portti ja groupid
    SERVER_IP = "172.20.241.9"  # Palvelimen IP
    PORT = 20000               # TCP-portti
    GROUP_ID = "3"  # Korvaa tämä omalla groupid:lläsi
    
    tcp_client(SERVER_IP, PORT, GROUP_ID)