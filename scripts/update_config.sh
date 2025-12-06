#!/bin/bash

# Script para atualizar config.yaml com os novos IPs

echo "Atualizando config.yaml com HBO Max..."

# Backup do config atual
cp config.yaml config.yaml.backup

# Atualizar targets no config.yaml
cat > /tmp/config_targets.yaml << 'EOF'
  targets:
    - name: "Disney Plus"
      ipv4: "34.110.155.89"
      ipv6: "2600:1901:0:84f4::80"
      
    - name: "HBO Max"
      ipv4: "13.249.98.109"
      ipv6: "2600:9000:2502:fa00:4:6cac:8b40:93a1"
      
    - name: "Spotify"
      ipv4: "35.186.224.24"
      ipv6: "2600:1901:1:7c5::"
EOF

echo "✅ Backup criado: config.yaml.backup"
echo ""
echo "📋 Copie e cole estes targets no seu config.yaml:"
echo ""
cat /tmp/config_targets.yaml
echo ""
echo "Ou edite manualmente:"
echo "  nano config.yaml"
