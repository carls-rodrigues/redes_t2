# Apresentação - Análise de Desempenho de Rede
## Serviços de Streaming via RIPE Atlas

---

## Slide 1: Introdução

### Objetivo do Trabalho
Analisar o desempenho de conectividade para três serviços de streaming populares:
- **Disney+**
- **HBO Max**
- **Spotify**

### Metodologia
- Plataforma: RIPE Atlas
- Medições: Traceroute IPv4 e IPv6
- Duração: 24 horas
- Frequência: A cada 60 minutos

---

## Slide 2: Probes Selecionadas

### Distribuição Geográfica
- **Total**: 45 probes
- **Continentes**: 5
- **Países por continente**: 3
- **Probes por país**: 3

### Continentes e Países

**Europa**: Alemanha, França, Holanda
**Ásia**: Japão, Singapura, Índia
**América do Norte**: EUA, Canadá, México
**América do Sul**: Brasil, Argentina, Chile
**Oceania**: Austrália, Nova Zelândia, Fiji

[INSERIR: Mapa com distribuição das probes]

---

## Slide 3: Destinos Medidos

### Disney+
- **IPv4**: [IP]
- **IPv6**: [IP]
- **Localização**: [Região]

### HBO Max
- **IPv4**: [IP]
- **IPv6**: [IP]
- **Localização**: [Região]

### Spotify
- **IPv4**: [IP]
- **IPv6**: [IP]
- **Localização**: [Região]

---

## Slide 4: Período das Medições

### Configuração
- **Início**: [Data/Hora]
- **Fim**: [Data/Hora]
- **Duração Total**: 24 horas
- **Intervalo**: 60 minutos
- **Total de Medições**: [Número]

### IDs das Medições
- Disney+ IPv4: [ID]
- Disney+ IPv6: [ID]
- HBO Max IPv4: [ID]
- HBO Max IPv6: [ID]
- Spotify IPv4: [ID]
- Spotify IPv6: [ID]

---

## Slide 5: Pipeline de Experimentação

### Arquitetura do Sistema

```
┌─────────────────┐
│  RIPE Atlas API │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Seleção Probes  │ ──► 45 probes em 5 continentes
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Criar Medições  │ ──► 6 medições (3 destinos × 2 protocolos)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Coletar Dados   │ ──► ~6.480 traceroutes
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Processar Dados │ ──► Extrair latência e hops
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Análise         │ ──► Agregações e comparações
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Visualização    │ ──► Gráficos e relatórios
└─────────────────┘
```

---

## Slide 6: Análise de Latência - Visão Geral

### Latência Média por Destino

[INSERIR: Gráfico de barras comparando IPv4 vs IPv6 para cada destino]

### Principais Descobertas
- [Descoberta 1]
- [Descoberta 2]
- [Descoberta 3]

---

## Slide 7: Latência ao Longo do Tempo

### Disney+
[INSERIR: Gráfico de linha temporal]

### HBO Max
[INSERIR: Gráfico de linha temporal]

### Spotify
[INSERIR: Gráfico de linha temporal]

---

## Slide 8: Latência por Região

### Por Continente
[INSERIR: Gráfico de barras por continente]

### Por País (Top 10)
[INSERIR: Gráfico de barras por país]

### Observações
- [Observação sobre diferenças regionais]
- [Observação sobre IPv4 vs IPv6]

---

## Slide 9: Quantidade de Saltos - Visão Geral

### Hops Médios por Destino

[INSERIR: Gráfico de barras comparando IPv4 vs IPv6]

### Principais Descobertas
- [Descoberta 1]
- [Descoberta 2]
- [Descoberta 3]

---

## Slide 10: Hops ao Longo do Tempo

### Variação de Rotas
[INSERIR: Gráfico mostrando variação de hops]

### Análise
- Estabilidade das rotas
- Mudanças detectadas
- Diferenças IPv4 vs IPv6

---

## Slide 11: Hops por Região

### Por Continente
[INSERIR: Gráfico de barras por continente]

### Por País (Top 10)
[INSERIR: Gráfico de barras por país]

---

## Slide 12: Comparação IPv4 vs IPv6

### Latência
| Destino | IPv4 (ms) | IPv6 (ms) | Diferença |
|---------|-----------|-----------|-----------|
| Disney+ | [valor]   | [valor]   | [%]       |
| HBO Max | [valor]   | [valor]   | [%]       |
| Spotify | [valor]   | [valor]   | [%]       |

### Quantidade de Saltos
| Destino | IPv4 | IPv6 | Diferença |
|---------|------|------|-----------|
| Disney+ | [n]  | [n]  | [n]       |
| HBO Max | [n]  | [n]  | [n]       |
| Spotify | [n]  | [n]  | [n]       |

---

## Slide 13: Conclusões

### Desempenho Geral
- [Conclusão sobre latência geral]
- [Conclusão sobre estabilidade]
- [Conclusão sobre cobertura geográfica]

### IPv4 vs IPv6
- [Conclusão sobre diferenças de desempenho]
- [Conclusão sobre disponibilidade]
- [Conclusão sobre rotas]

### Diferenças entre Serviços
- [Conclusão sobre Disney+]
- [Conclusão sobre HBO Max]
- [Conclusão sobre Spotify]

---

## Slide 14: Infraestrutura dos Serviços

### Observações sobre CDN
- [Observação sobre distribuição de servidores]
- [Observação sobre otimizações regionais]
- [Observação sobre redundância]

### Implicações para Usuários
- [Implicação 1]
- [Implicação 2]
- [Implicação 3]

---

## Slide 15: Equipe e Ferramentas

### Equipe
- [Nome 1] - [Matrícula]
- [Nome 2] - [Matrícula]
- [Nome 3] - [Matrícula]
- [Nome 4] - [Matrícula]

### Ferramentas Utilizadas
- **Plataforma**: RIPE Atlas
- **Linguagem**: Python 3
- **Bibliotecas**: ripe.atlas.cousteau, pandas, matplotlib, seaborn
- **Análise**: Jupyter Notebooks (opcional)
- **Visualização**: Matplotlib, Seaborn

### Repositório
[Link para repositório, se aplicável]

---

## Perguntas?

### Contato
[Emails da equipe]

### Referências
- RIPE Atlas: https://atlas.ripe.net/
- Documentação: https://atlas.ripe.net/docs/
- API: https://atlas.ripe.net/docs/apis/

---

## Notas para Apresentação

### Tempo Estimado por Slide (15 minutos total)
1. Introdução: 1 min
2. Probes: 1 min
3. Destinos: 1 min
4. Período: 0.5 min
5. Pipeline: 2 min
6. Latência Geral: 1 min
7. Latência Temporal: 1.5 min
8. Latência Regional: 1.5 min
9. Hops Geral: 1 min
10. Hops Temporal: 1 min
11. Hops Regional: 1 min
12. Comparação: 1.5 min
13. Conclusões: 2 min
14. Infraestrutura: 1 min
15. Equipe: 0.5 min

### Dicas de Apresentação
- Pratique a transição entre slides
- Prepare explicações para cada gráfico
- Antecipe perguntas sobre metodologia
- Tenha dados extras prontos se perguntarem
- Mantenha ritmo constante
