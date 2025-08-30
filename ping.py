from scapy.all import *

def interceptar_paquete(pkt):
    if pkt[IP].src == "8.8.8.8":
        print("Interceptat un paquet de 8.8.8.8")

        # Cambiar la IP de destino para que se descarte (IP no válida o no enrutada)
        pkt[IP].src = "10.168.26.1"  # Una IP que no responde
        pkt[IP].dst = "1.168.26.1"  # Una IP que no responde

        pkt[Ether].dst="00:00:00:00:00:01"


        sendp(pkt)
        print("Paquet modificat i reenviat amb destí fals")
    else:
        pass  # Ignora otros paquetes

print("Esperant pings cap a 8.8.8.8... (Ctrl+C per sortir)")
sniff(filter="icmp", prn=interceptar_paquete)

