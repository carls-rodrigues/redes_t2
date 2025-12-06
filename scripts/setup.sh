#!/bin/bash

# Script de setup completo do projeto

echo "=========================================="
echo "SETUP DO PROJETO RIPE ATLAS"
echo "=========================================="

# Cores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 1. Verificar se está no diretório correto
if [ ! -f "requirements.txt" ]; then
    echo -e "${RED}❌ Erro: Execute este script do diretório raiz do projeto${NC}"
    exit 1
fi

# 2. Criar ambiente virtual
echo -e "\n${YELLOW}📦 Criando ambiente virtual...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✅ Ambiente virtual criado${NC}"
else
    echo -e "${GREEN}✅ Ambiente virtual já existe${NC}"
fi

# 3. Ativar ambiente virtual
echo -e "\n${YELLOW}🔌 Ativando ambiente virtual...${NC}"
source venv/bin/activate

# 4. Atualizar pip
echo -e "\n${YELLOW}⬆️  Atualizando pip...${NC}"
pip install --upgrade pip > /dev/null 2>&1

# 5. Instalar dependências
echo -e "\n${YELLOW}📚 Instalando dependências...${NC}"
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Dependências instaladas${NC}"
else
    echo -e "${RED}❌ Erro ao instalar dependências${NC}"
    exit 1
fi

# 6. Criar config.yaml se não existir
echo -e "\n${YELLOW}⚙️  Configurando arquivo de configuração...${NC}"
if [ ! -f "config.yaml" ]; then
    cp config.yaml.example config.yaml
    echo -e "${GREEN}✅ Arquivo config.yaml criado${NC}"
    echo -e "${YELLOW}⚠️  IMPORTANTE: Edite config.yaml e adicione sua API key!${NC}"
else
    echo -e "${GREEN}✅ Arquivo config.yaml já existe${NC}"
fi

# 7. Tornar scripts executáveis
echo -e "\n${YELLOW}🔧 Tornando scripts executáveis...${NC}"
chmod +x scripts/*.sh
echo -e "${GREEN}✅ Scripts configurados${NC}"

# 8. Verificar instalação
echo -e "\n${YELLOW}🔍 Verificando instalação...${NC}"
python -c "import ripe.atlas.cousteau; print('✅ RIPE Atlas library OK')"
python -c "import pandas; print('✅ Pandas OK')"
python -c "import matplotlib; print('✅ Matplotlib OK')"

echo -e "\n=========================================="
echo -e "${GREEN}✅ SETUP CONCLUÍDO!${NC}"
echo -e "=========================================="

echo -e "\n${YELLOW}PRÓXIMOS PASSOS:${NC}"
echo "1. Edite config.yaml e adicione sua API key do RIPE Atlas"
echo "2. Execute: ./scripts/discover_ips.sh (para descobrir IPs dos serviços)"
echo "3. Atualize os IPs em config.yaml"
echo "4. Execute: python src/measurements/select_probes.py"
echo ""
echo "Consulte docs/USAGE_GUIDE.md para instruções completas."
