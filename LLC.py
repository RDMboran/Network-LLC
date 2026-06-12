from scapy.all import Dot3, LLC, Raw, wrpcap

# Sahte MAC adresleri
src_mac = "00:11:22:33:44:55"
dst_mac = "66:77:88:99:AA:BB"

frame = (
    Dot3(src=src_mac, dst=dst_mac) /
    LLC(dsap=0x42, ssap=0x42, ctrl=0x03) /
    Raw(load=b"Bilgisayar Aglari Odevi")
)

wrpcap("llc_frame.pcap", [frame])

print("PCAP dosyasi olusturuldu: llc_frame.pcap")