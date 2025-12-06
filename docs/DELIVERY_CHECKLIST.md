# Checklist de Entrega - Trabalho RIPE Atlas

## Antes da Entrega

### 1. Códigos
- [ ] Todos os scripts estão documentados com docstrings
- [ ] Comentários explicativos em trechos complexos
- [ ] Código segue boas práticas Python (PEP 8)
- [ ] Não há senhas ou API keys no código
- [ ] README.md está atualizado

### 2. Dados e Medições
- [ ] Lista de IDs das medições está em `data/processed/measurement_ids.json`
- [ ] Arquivo separado com lista de IDs para entrega
- [ ] Dados brutos salvos em `data/raw/`
- [ ] Dados processados em `data/processed/`
- [ ] Gráficos gerados em `output/graphs/`

### 3. Documentação
- [ ] Descrição das probes utilizadas
- [ ] Descrição dos alvos medidos
- [ ] Período exato das medições
- [ ] Explicação do pipeline desenvolvido
- [ ] Análises realizadas documentadas
- [ ] Conclusões escritas

### 4. Apresentação
- [ ] Slides criados (15 slides recomendados)
- [ ] Gráficos inseridos nos slides
- [ ] Tempo de apresentação testado (15 minutos)
- [ ] Roteiro de apresentação preparado
- [ ] Divisão de falas entre membros da equipe

### 5. Vídeo
- [ ] Vídeo gravado
- [ ] Duração: aproximadamente 15 minutos
- [ ] Qualidade de áudio adequada
- [ ] Qualidade de vídeo adequada
- [ ] Vídeo enviado para plataforma (YouTube, Drive, etc.)
- [ ] Link do vídeo testado e acessível

### 6. Arquivo Compactado
- [ ] Nome do arquivo: `NUM_MATRICULA1_NUMMATRICULA2.tar.gz`
- [ ] Contém todos os códigos
- [ ] Contém lista de IDs das medições
- [ ] Contém slides da apresentação
- [ ] Contém arquivo com link do vídeo
- [ ] Tamanho do arquivo verificado (não muito grande)

## Estrutura do Arquivo Compactado

```
NUM_MATRICULA1_NUMMATRICULA2/
├── README.md
├── requirements.txt
├── config.yaml.example
├── src/
│   ├── measurements/
│   │   ├── select_probes.py
│   │   ├── start_measurements.py
│   │   └── fetch_results.py
│   ├── analysis/
│   │   ├── analyze_latency.py
│   │   └── analyze_hops.py
│   ├── visualization/
│   │   ├── plot_helpers.py
│   │   └── generate_graphs.py
│   └── utils/
│       ├── config_loader.py
│       ├── atlas_client.py
│       └── data_processor.py
├── docs/
│   ├── USAGE_GUIDE.md
│   ├── PRESENTATION_TEMPLATE.md
│   └── MEASUREMENT_IDS.txt          # Lista de IDs das medições
├── output/
│   └── graphs/                       # Gráficos gerados
│       ├── latency_*.png
│       └── hops_*.png
├── slides/
│   └── apresentacao.pdf              # Slides da apresentação
└── VIDEO_LINK.txt                    # Link para o vídeo
```

## Comandos para Criar Arquivo Compactado

```bash
# 1. Criar arquivo com link do vídeo
echo "https://youtube.com/watch?v=..." > VIDEO_LINK.txt

# 2. Criar arquivo com IDs das medições
cat data/processed/measurement_ids.json | jq -r '.measurements[].id' > docs/MEASUREMENT_IDS.txt

# 3. Criar diretório slides/ e copiar apresentação
mkdir -p slides
cp caminho/para/apresentacao.pdf slides/

# 4. Voltar ao diretório pai
cd /home/cerf/development/college

# 5. Criar arquivo compactado (substituir pelos números de matrícula)
tar -czf NUM_MATRICULA1_NUMMATRICULA2.tar.gz \
    --exclude='redes_t2/venv' \
    --exclude='redes_t2/.git' \
    --exclude='redes_t2/data/raw' \
    --exclude='redes_t2/config.yaml' \
    redes_t2/

# 6. Verificar conteúdo do arquivo
tar -tzf NUM_MATRICULA1_NUMMATRICULA2.tar.gz | head -20

# 7. Verificar tamanho
ls -lh NUM_MATRICULA1_NUMMATRICULA2.tar.gz
```

## Critérios de Avaliação

### Apresentação (2,5 pontos)
- [ ] Conteúdo solicitado está presente
- [ ] Resultados bem explicados
- [ ] Conteúdo bem organizado

### Clareza das Explicações Individuais (1,5 ponto)
- [ ] Cada membro demonstra conhecimento sobre o trabalho
- [ ] Respostas claras a perguntas

### Códigos e Documentação (0,5 ponto)
- [ ] Código documentado
- [ ] Código de fácil entendimento
- [ ] Comentários úteis

### Adequação ao Tempo (0,5 ponto)
- [ ] Apresentação em aproximadamente 15 minutos
- [ ] Tempo bem distribuído entre tópicos

## Checklist Final

- [ ] Revisei todos os códigos
- [ ] Testei todos os scripts
- [ ] Verifiquei todos os gráficos
- [ ] Revisei a apresentação
- [ ] Testei o link do vídeo
- [ ] Verifiquei o arquivo compactado
- [ ] Confirmei que não há plágio
- [ ] Todos os membros revisaram o material

## Observações Importantes

⚠️ **PLÁGIO**: Códigos copiados/plagiados resultarão em nota zero para todos os envolvidos.

⚠️ **FORMATO DO ARQUIVO**: Certifique-se de usar o formato correto: `NUM_MATRICULA1_NUMMATRICULA2.tar.gz`

⚠️ **LINK DO VÍDEO**: Verifique se o link está acessível e o vídeo está público ou não listado.

⚠️ **TAMANHO**: Se o arquivo estiver muito grande, considere excluir dados brutos (mantenha apenas os processados).
