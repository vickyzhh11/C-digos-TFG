
from scapy.all import PcapReader, DNS, DNSQR
from collections import Counter

CAPTURAS = {
    "iodine": "iodine_lab.pcap",
    "TP-Link": "UNSW/TPLinkSmartPlug_DNS_queries.pcapng"
}

def analizar_captura(nombre, ruta):
    total_paquetes = 0
    consultas_dns = 0
    longitudes = []
    tipos_consulta = Counter()

    with PcapReader(ruta) as paquetes:
        for paquete in paquetes:
            total_paquetes += 1

            if DNS in paquete and DNSQR in paquete:
                dns = paquete[DNS]

                if dns.qr == 0 and dns.qdcount > 0:
                    consultas_dns += 1

                    dominio = dns.qd.qname.decode(
                        "utf-8", errors="replace"
                    ).rstrip(".")

                    longitudes.append(len(dominio))
                    tipos_consulta[dns.qd.qtype] += 1

    print(f"\n--- {nombre} ---")
    print(f"Paquetes totales: {total_paquetes}")
    print(f"Consultas DNS: {consultas_dns}")

    if longitudes:
        media = sum(longitudes) / len(longitudes)
        print(f"Longitud media: {media:.2f} caracteres")
        print(f"Longitud minima: {min(longitudes)}")
        print(f"Longitud maxima: {max(longitudes)}")

    print(f"Tipos de consulta (codigos DNS): {dict(tipos_consulta)}")


for nombre, ruta in CAPTURAS.items():
    analizar_captura(nombre, ruta)
