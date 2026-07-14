#!/usr/bin/env python3


from mininet.net import Mininet
from mininet.cli import CLI


def make_network():
    net = Mininet()

    # creating hosts
    print("making the hosts")
    h1 = net.addHost('h1', ip = '10.0.0.1/24', mac = '00:00:00:00:00:01')
    h2 = net.addHost('h2', ip = '10.0.0.2/24', mac = '00:00:00:00:00:02')
    h3 = net.addHost('h3', ip = '10.0.0.3/24', mac = '00:00:00:00:00:03')

    # creating the switch
    print("making the switch")
    sw = net.addHost('sw', ip=None)

    #creating the links
    print("making the lists")
    net.addLink(h1, sw) #'sw-eth0'
    net.addLink(h2, sw) #'sw-eth1'
    net.addLink(h3, sw) #'sw-eth2'






if __name__ == '__main__':
    make_network()


