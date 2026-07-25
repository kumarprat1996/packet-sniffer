from scapy.all import sniff, Raw

def catch_packets(packet):
    if packet.haslayer(Raw):
        payload = packet[Raw].load.decode(errors='ignore') # Does the packet catching, decodes it to human-readable form, the errors part ignores the bytes not easily decodable 
        #Only prints complete data; ignores incomplete/missing packets
        if len(payload) > 10:
            print(payload)


print("Starting packet sniffer...")
sniff(iface="en0",filter="tcp port 8000", prn=catch_packets,store=False) # Sniffs packets on the Wi-Fi interface, filters for TCP packets on port 80 (HTTP), and calls catch_packets for each packet
