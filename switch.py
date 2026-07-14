#!/usr/bin/env python3
from scapy.all import sniff, sendp, Ether

tabela_mac = {}

interfete = ["sw-eth0", "sw-eth1", "sw-eth2"]

def proceseaza_pachete(pachet):
    if not pachet.haslayer(Ether):
        return
    
    mac_sursa = pachet[Ether].src
    mac_destinatie = pachet[Ether].dst
    interfata_intrare = pachet.sniffed_on

    #verific daca in dictionarul meu fix sursa are acea interfata
    if tabela_mac.get(mac_sursa) != interfata_intrare:
        #debug print
        print(f"switch-ul a invatat legatura {mac_sursa} - {interfata_intrare}")
    tabela_mac[mac_sursa] = interfata_intrare

    #verific daca mac-ul destinatie exista in tabel si trim pachetul pe acea interfata
    if mac_destinatie in tabela_mac:
        interfata_iesire = tabela_mac[mac_destinatie]
        if interfata_iesire != interfata_intrare:
            sendp(pachet, iface = interfata_iesire, verbose = False)
    else:
        for iface in interfete :
            if iface != interfata_intrare:
                sendp(pachet, iface=iface, verbose = False)

print("Switch is running")
sniff(iface = interfete, prn = proceseaza_pachete, store = 0, filter = "inbound")