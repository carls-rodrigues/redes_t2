# RIPE Atlas Network Performance Analysis

## RIPE Atlas Network Performance Analysis

Análise de desempenho de rede para serviços de streaming usando RIPE Atlas, comparando conectividade IPv4 e IPv6 em escala global.

## 📊 Visão Geral

Este projeto realiza medições de desempenho de rede para três serviços de streaming populares:
- **Disney+** (streaming de vídeo)
- **HBO Max** (streaming de vídeo)
- **Spotify** (streaming de áudio)

### Objetivos

- Analisar latência e quantidade de saltos (hop count) em traceroutes IPv4 e IPv6
- Comparar desempenho entre protocolos (IPv4 vs IPv6)
- Agregar dados por país e continente
- Visualizar variações temporais ao longo de 24 horas

### Metodologia

- **Plataforma**: RIPE Atlas
- **Probes**: 45 probes distribuídas em 5 continentes (3 países × 3 probes por continente)
- **Tipo**: Traceroute IPv4 e IPv6
- **Duração**: 24 horas
- **Intervalo**: 60 minutos
- **Protocolo**: ICMP

## 🚀 Quick Start

### 1. Pré-requisitos

- Python 3.11+
- Conta no [RIPE Atlas](https://atlas.ripe.net/)
- API Key do RIPE Atlas ([obter aqui](https://atlas.ripe.net/keys/))
- Créditos RIPE Atlas (~200k para medições de 24h)

### 2. Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/redes_t2.git
cd redes_t2

# Crie ambiente virtual (recomendado: conda)
conda create -n redes python=3.11 -y
conda activate redes

# Instale dependências
pip install -r requirements.txt

# Configure API key
cp config.yaml.example config.yaml
# Edite config.yaml e adicione sua API key
```

### 3. Uso Básico

```bash
# 1. Selecionar probes
python src/measurements/select_probes.py

# 2. Teste piloto (IMPORTANTE - valida configuração)
python src/measurements/test_pilot.py
python src/measurements/fetch_test_results.py

# 3. Iniciar medições de 24h (somente após validar teste)
python src/measurements/start_measurements.py

# 4. Aguardar 24 horas...

# 5. Coletar resultados
python src/measurements/fetch_results.py

# 6. Analisar dados
python src/analysis/analyze_latency.py
python src/analysis/analyze_hops.py

# 7. Gerar gráficos
python src/visualization/generate_graphs.py
```

## 📁 Estrutura do Projeto

```
redes_t2/
├── src/
│   ├── measurements/      # Scripts de medição
│   │   ├── select_probes.py
│   │   ├── test_pilot.py
│   │   ├── start_measurements.py
│   │   └── fetch_results.py
│   ├── analysis/          # Scripts de análise
│   │   ├── analyze_latency.py
│   │   └── analyze_hops.py
│   ├── visualization/     # Geração de gráficos
│   │   ├── plot_helpers.py
│   │   └── generate_graphs.py
│   └── utils/             # Utilitários
│       ├── config_loader.py
│       ├── atlas_client.py
│       └── data_processor.py
├── data/
│   ├── raw/              # Dados brutos (JSON)
│   └── processed/        # Dados processados (CSV)
├── output/
│   └── graphs/           # Gráficos gerados (PNG)
├── docs/                 # Documentação
├── scripts/              # Scripts auxiliares
├── config.yaml.example   # Template de configuração
└── requirements.txt      # Dependências Python
```

## 🔧 Configuração

### config.yaml

```yaml
ripe_atlas:
  api_key: "SUA_API_KEY_AQUI"

measurements:
  duration: 86400   # 24 horas
  interval: 3600    # 60 minutos
  protocol: "ICMP"

probes:
  total: 45
  continents: 5
  countries_per_continent: 3
  probes_per_country: 3
```

### Descobrir IPs dos Serviços

```bash
./scripts/discover_ips.sh
```

Atualize os IPs em `config.yaml` conforme necessário.

## 📊 Análises Geradas

### Latência
- Variação temporal (24 horas)
- Comparação IPv4 vs IPv6
- Agregação por país
- Agregação por continente

### Quantidade de Saltos
- Variação temporal
- Comparação IPv4 vs IPv6
- Agregação geográfica
- Análise de variação de rotas

## 📈 Visualizações

Os gráficos são gerados automaticamente em `output/graphs/`:
- Séries temporais de latência
- Comparações IPv4/IPv6
- Distribuições por país/continente
- Análises de hop count

## 📚 Documentação

- **[USAGE_GUIDE.md](docs/USAGE_GUIDE.md)** - Guia detalhado de uso
- **[PRESENTATION_TEMPLATE.md](docs/PRESENTATION_TEMPLATE.md)** - Template para apresentação
- **[DELIVERY_CHECKLIST.md](docs/DELIVERY_CHECKLIST.md)** - Checklist de entrega
- **[CONDA_SETUP.md](docs/CONDA_SETUP.md)** - Setup com Conda

## ⚠️ Notas Importantes

### Créditos RIPE Atlas
- Teste piloto: ~50 créditos
- Medições 24h (45 probes, 60min): ~200k créditos
- Verifique seu saldo em: https://atlas.ripe.net/credits/

### Teste Piloto
**SEMPRE execute o teste piloto antes das medições de 24h!**
- Valida configuração
- Verifica se destinos respondem
- Custo mínimo (~50 créditos)
- Evita desperdício de créditos

### Limitações
- Alguns serviços podem bloquear ICMP
- IPs de CDN podem mudar
- Nem todas as probes suportam IPv6
- Intervalo mínimo do RIPE Atlas: 240s

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor:
1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja [LICENSE](LICENSE) para mais detalhes.

## 👥 Autores

Projeto desenvolvido como trabalho acadêmico de Redes de Computadores.

## 🔗 Links Úteis

- [RIPE Atlas](https://atlas.ripe.net/)
- [RIPE Atlas API Documentation](https://atlas.ripe.net/docs/apis/)
- [Cousteau Library](https://github.com/RIPE-NCC/ripe-atlas-cousteau)

---

**Nota**: Este é um projeto acadêmico. Os dados e análises são para fins educacionais.
