#!/bin/bash
# setup_ecdsa.sh
# Generates an ECDSA key for iOS 9 to successfully handshake with modern OpenSSH servers

echo "Generating ECDSA key to prevent RSA cipher mismatch..."

if [ -f ~/.ssh/id_ecdsa ]; then
    echo "ECDSA key already exists at ~/.ssh/id_ecdsa"
else
    ssh-keygen -t ecdsa -b 521 -f ~/.ssh/id_ecdsa -N ""
fi

echo "==================================================================="
echo "Action Required:"
echo "Copy the public key below and add it to your OCI VM's ~/.ssh/authorized_keys file:"
echo "==================================================================="
cat ~/.ssh/id_ecdsa.pub
echo "==================================================================="
echo "Once added, you can connect via: ssh -i ~/.ssh/id_ecdsa user@your_ip"
