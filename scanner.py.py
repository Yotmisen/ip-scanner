

import socket

def scan_ports(target_ip):
    print(f"\nEscaneando {target_ip} del puerto 1 al 200...\n")

    for port in range(1, 201):
        try:
            # Crear socket
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(2)  # Timeout de 2 segundos

            # Intentar conexión
            result = s.connect_ex((target_ip, port))

            if result == 0:
                print(f"[+] Puerto {port} ABIERTO")

                try:
                    # Intentar capturar banner
                    banner = s.recv(1024).decode().strip()
                    if banner:
                        print(f"    Banner: {banner}")
                except:
                    print("    No se pudo capturar banner")

            s.close()

        except Exception as e:
            print(f"Error en puerto {port}: {e}")

    print("\nEscaneo finalizado.")

if __name__ == "__main__":
    target = input("Ingresa la IP objetivo: ")
    scan_ports(target)