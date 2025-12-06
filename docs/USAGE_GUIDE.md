# Guia de Uso do Projeto RIPE Atlas

## Passo a Passo Completo

### 1. Configuração Inicial

#### 1.1 Criar Ambiente Virtual

```bash
cd /home/cerf/development/college/redes_t2
python3 -m venv venv
source venv/bin/activate
```

#### 1.2 Instalar Dependências

```bash
pip install -r requirements.txt
```

#### 1.3 Configurar API Key

```bash
# Copiar arquivo de exemplo
cp config.yaml.example config.yaml

# Editar config.yaml e adicionar sua API key do RIPE Atlas
# Obtenha sua key em: https://atlas.ripe.net/keys/
nano config.yaml
```

**IMPORTANTE**: Antes de prosseguir, você precisa:
1. Criar conta no RIPE Atlas: https://access.ripe.net/registration
2. Obter créditos para medições
3. Gerar uma API key em: https://atlas.ripe.net/keys/

#### 1.4 Verificar IPs dos Destinos

Os IPs em `config.yaml.example` são exemplos. Você deve verificar os IPs reais:

```bash
# Para Disney+
nslookup disneyplus.com

# Para HBO Max
nslookup hbomax.com

# Para Spotify
nslookup spotify.com
```

Atualize os IPs em `config.yaml` com os valores reais.

### 2. Seleção de Probes

Execute o script para selecionar as 45 probes:

```bash
python src/measurements/select_probes.py
```

Este script irá:
- Buscar probes ativas nos países configurados
- Priorizar probes com suporte IPv4 e IPv6
- Salvar a lista em `data/processed/selected_probes.json`

**Saída esperada**: Lista de 45 probes distribuídas em 5 continentes.

### 3. TESTE PILOTO (⚠️ NÃO PULE ESTE PASSO!)

**ANTES** de iniciar as medições de 24 horas, execute um teste piloto para validar a configuração:

```bash
python src/measurements/test_pilot.py
```

Este script irá:
- Criar medições ONE-OFF (executam apenas 1 vez)
- Usar apenas 1 probe de teste
- Testar todos os destinos configurados
- **Custo: ~50 créditos** (vs ~300k para medições completas)

**Aguarde 2-5 minutos** e então valide os resultados:

```bash
python src/measurements/fetch_test_results.py
```

**Se o teste for bem-sucedido**, prossiga para o próximo passo.
**Se houver problemas**, corrija os IPs em `config.yaml` antes de continuar.

### 4. Iniciar Medições de 24 Horas

**SOMENTE após validar o teste piloto**, execute:

```bash
python src/measurements/start_measurements.py
```

Este script irá:
- Criar medições de traceroute IPv4 e IPv6 para cada destino
- Configurar duração de 24 horas com intervalo de 60 minutos
- Salvar os IDs das medições em `data/processed/measurement_ids.json`

**IMPORTANTE**: Anote os IDs das medições! Você precisará deles para o relatório final.

**Aguarde 24 horas** para que as medições sejam concluídas.

### 5. Coletar Resultados

Após 24 horas, execute:

```bash
python src/measurements/fetch_results.py
```

Este script irá:
- Buscar todos os resultados via API do RIPE Atlas
- Salvar dados brutos em `data/raw/`
- Gerar estatísticas de coleta

### 6. Analisar Dados

#### 6.1 Análise de Latência

```bash
python src/analysis/analyze_latency.py
```

Gera análises de latência:
- Por destino e protocolo (IPv4 vs IPv6)
- Por país
- Por continente
- Série temporal

#### 6.2 Análise de Quantidade de Saltos

```bash
python src/analysis/analyze_hops.py
```

Gera análises de hops:
- Por destino e protocolo
- Por país
- Por continente
- Variação de rotas

### 7. Gerar Gráficos

```bash
python src/visualization/generate_graphs.py
```

Gera todos os gráficos requeridos:
- Latência ao longo do tempo
- Comparação IPv4 vs IPv6
- Agregações por país e continente
- Quantidade de saltos

**Saída**: Gráficos em `output/graphs/`

### 8. Preparar Apresentação

#### 8.1 Revisar Documentação

Verifique os arquivos gerados:
- `data/processed/selected_probes.json` - Lista de probes
- `data/processed/measurement_ids.json` - IDs das medições
- `data/processed/*.csv` - Análises processadas
- `output/graphs/*.png` - Gráficos

#### 8.2 Criar Slides

Use os gráficos e análises para criar sua apresentação de 15 minutos incluindo:
1. Descrição das probes utilizadas
2. Descrição dos alvos medidos
3. Período das medições
4. Visão do pipeline desenvolvido
5. Análises realizadas
6. Conclusões

### 9. Preparar Entrega

#### 9.1 Verificar Arquivos

Certifique-se de que você tem:
- ✅ Códigos documentados e comentados
- ✅ Lista de IDs das medições (`data/processed/measurement_ids.json`)
- ✅ Slides da apresentação
- ✅ Link do vídeo

#### 9.2 Criar Arquivo Compactado

```bash
# Voltar ao diretório pai
cd /home/cerf/development/college

# Criar arquivo compactado (substitua pelos números de matrícula)
tar -czf NUM_MATRICULA1_NUMMATRICULA2.tar.gz redes_t2/
```

## Estrutura de Arquivos Gerados

```
redes_t2/
├── data/
│   ├── raw/                          # Dados brutos do RIPE Atlas
│   │   ├── msm_*.json               # Resultados de cada medição
│   │   └── collection_stats.json    # Estatísticas de coleta
│   └── processed/                    # Dados processados
│       ├── selected_probes.json     # Probes selecionadas
│       ├── measurement_ids.json     # IDs das medições
│       ├── all_results.csv          # Todos os resultados
│       ├── latency_*.csv            # Análises de latência
│       └── hops_*.csv               # Análises de hops
└── output/
    └── graphs/                       # Gráficos gerados
        ├── latency_*.png
        └── hops_*.png
```

## Troubleshooting

### Erro: API key inválida
- Verifique se copiou a key corretamente em `config.yaml`
- Certifique-se de que a key está ativa em https://atlas.ripe.net/keys/

### Erro: Créditos insuficientes
- Verifique seu saldo em https://atlas.ripe.net/my/
- Solicite mais créditos ao professor

### Erro: Nenhuma probe encontrada
- Alguns países podem ter poucas probes disponíveis
- Tente países alternativos no mesmo continente
- Edite `config.yaml` com países diferentes

### Erro: Destino não responde
- Verifique se o IP está correto
- Teste manualmente: `ping <ip>` ou `traceroute <ip>`
- Alguns serviços podem bloquear ICMP
- Considere usar destinos alternativos

## Dicas para a Apresentação

1. **Probes**: Mostre mapa com distribuição geográfica
2. **Pipeline**: Crie diagrama mostrando fluxo de dados
3. **Análises**: Destaque diferenças significativas entre IPv4 e IPv6
4. **Conclusões**: Relacione resultados com infraestrutura dos serviços de streaming
5. **Tempo**: Pratique para manter em 15 minutos

## Divisão de Tarefas (4 pessoas)

**Pessoa 1**: Configuração e medições
- Setup do ambiente
- Seleção de probes
- Iniciar medições
- Coletar resultados

**Pessoa 2**: Análise de dados
- Executar análises de latência
- Executar análises de hops
- Validar dados
- Documentar descobertas

**Pessoa 3**: Visualização
- Gerar gráficos
- Criar slides
- Preparar material visual
- Editar vídeo

**Pessoa 4**: Documentação e apresentação
- Escrever conclusões
- Preparar roteiro do vídeo
- Gravar apresentação
- Preparar entrega final
