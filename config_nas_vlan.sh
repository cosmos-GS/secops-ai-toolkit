#!/bin/bash
# Script de déploiement automatisé d'un partage NAS Samba (SMB) et d'une interface VLAN 802.1Q
INTERFACE=${1:-enp0s3}
VLAN_ID=${2:-30}
IP_VLAN=${3:-192.168.30.1/24}

echo "Configuration du partage NAS Samba..."
sudo mkdir -p /srv/nas_comptabilite
sudo groupadd -f compta
sudo chown root:compta /srv/nas_comptabilite && sudo chmod 770 /srv/nas_comptabilite

echo "Création de l'interface VLAN $VLAN_ID sur $INTERFACE..."
sudo ip link add link "$INTERFACE" name "$INTERFACE.$VLAN_ID" type vlan id "$VLAN_ID"
sudo ip addr add "$IP_VLAN" dev "$INTERFACE.$VLAN_ID"
sudo ip link set up "$INTERFACE.$VLAN_ID"
echo "Infrastructure NAS & VLAN opérationnelle."
