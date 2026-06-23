from scapy.all import sniff, IP

def packet_callback(packet):
    if packet.haslayer(IP):
        print("\n" + "=" * 50)
        print("Source IP      :", packet[IP].src)
        print("Destination IP :", packet[IP].dst)
        print("Protocol       :", packet[IP].proto)
        print("Packet Length  :", len(packet))

print("Starting Network Sniffer...")
print("Capturing 10 packets...\n")

sniff(prn=packet_callback, count=10)

print("\nPacket capture completed.")