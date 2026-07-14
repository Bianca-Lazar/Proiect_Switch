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

    net.start()

    # opreste rutarea nativa pe acest host
    sw.cmd('sysctl -w net.ipv4.ip_forward=0')
           
    #deactivate IPv6 due to the great amount of messages
    for node in net.hosts:
        node.cmd('sysctl -w net.ipv6.conf.all.disable_ipv6=1')
        node.cmd('sysctl -w net.ipv6.conf.default.disable_ipv6=1')

    print("we save the logs in /tmp")
    sw.cmd('python3 switch.py > /tmp/sw.log 2>&1 &')

    print("done, let's enter minet CLI")
    CLI(net)


    sw.cmd('kill %python3')
    net.stop()


if __name__ == '__main__':
    make_network()


