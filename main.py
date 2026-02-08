import subprocess


def obtener_interfaces():
    subprocess.run(
        ["powershell", "-Command", "Get-NetAdapter | Select-Object Name, Status"],
        text=True
    )

def poner_ip_dinamica(interfaz):
    subprocess.run(
        ["powershell", "-Command", f"""
        Get-NetIPAddress -InterfaceAlias "{interfaz}" -AddressFamily IPv4 |
            Remove-NetIPAddress -Confirm:$false
        Set-NetIPInterface -InterfaceAlias "{interfaz}" -Dhcp Enabled
        """],
        text=True
    )


def poner_ip_fija(interfaz, ip):
    gateway = ip.rsplit(".", 1)[0] + ".1"

    subprocess.run(
        ["powershell", "-Command", f"""
        Set-NetIPInterface -InterfaceAlias "{interfaz}" -Dhcp Disabled
        Get-NetIPAddress -InterfaceAlias "{interfaz}" -AddressFamily IPv4 |
            Remove-NetIPAddress -Confirm:$false
        New-NetIPAddress -InterfaceAlias "{interfaz}" `
            -IPAddress {ip} `
            -PrefixLength 24 `
            -DefaultGateway {gateway}
        """],
        text=True
    )


# =======================
# PROGRAMA PRINCIPAL
# =======================

print("=== Interfaces disponibles ===")
obtener_interfaces()

interfaz = input("Nombre exacto de la interfaz: ").strip()
modo = input("¿IP fija o dinámica? (f/d): ").strip().lower()

if modo == "f":
    ip = input("Introduce la IP fija (ej. 192.168.1.50): ").strip()
    poner_ip_fija(interfaz, ip)
    print("IP fija configurada")

elif modo == "d":
    poner_ip_dinamica(interfaz)
    print("IP dinámica activada")

else:
    print("Opción no válida")
