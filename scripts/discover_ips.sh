#!/bin/bash

# Script auxiliar para descobrir IPs dos serviços de streaming

echo "=========================================="
echo "DESCOBERTA DE IPs - SERVIÇOS DE STREAMING"
echo "=========================================="

echo ""
echo "1. Disney Plus"
echo "----------------------------------------"
echo "Resolvendo disneyplus.com..."
dig +short disneyplus.com A | grep -E '^[0-9]+\.' | head -n 1
echo "IPv6:"
dig +short disneyplus.com AAAA | grep -E '^[0-9a-f:]+' | head -n 1

echo ""
echo "2. HBO Max"
echo "----------------------------------------"
echo "Resolvendo hbomax.com..."
dig +short hbomax.com A | grep -E '^[0-9]+\.' | head -n 1
echo "IPv6:"
dig +short hbomax.com AAAA | grep -E '^[0-9a-f:]+' | head -n 1

echo ""
echo "3. Spotify"
echo "----------------------------------------"
echo "Resolvendo spotify.com..."
dig +short spotify.com A | grep -E '^[0-9]+\.' | head -n 1
echo "IPv6:"
dig +short spotify.com AAAA | grep -E '^[0-9a-f:]+' | head -n 1

echo ""
echo "=========================================="
echo "IMPORTANTE:"
echo "- Copie estes IPs para config.yaml"
echo "- Teste se respondem a ping/traceroute"
echo "- Alguns IPs podem mudar (CDN)"
echo "=========================================="
