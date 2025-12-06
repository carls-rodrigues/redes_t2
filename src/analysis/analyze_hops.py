"""
Script para análise de quantidade de saltos (hops) dos resultados de traceroute.

Processa os dados brutos e gera análises agregadas por probe, país e continente.
"""

import sys
import json
from pathlib import Path
import pandas as pd
import numpy as np

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.data_processor import DataProcessor


def analyze_hops(df: pd.DataFrame) -> dict:
    """
    Analisa quantidade de saltos dos resultados.
    
    Args:
        df: DataFrame com resultados
        
    Returns:
        Dicionário com análises
    """
    analyses = {}
    
    # Remove resultados sem hop_count
    df_valid = df[df['hop_count'].notna()].copy()
    
    print(f"\n📊 Análise de Quantidade de Saltos")
    print(f"   Resultados válidos: {len(df_valid)}/{len(df)}")
    
    # 1. Análise por destino e protocolo (IPv4 vs IPv6)
    print(f"\n1️⃣  Por Destino e Protocolo:")
    by_target_af = df_valid.groupby(['target', 'af'])['hop_count'].agg([
        ('média', 'mean'),
        ('mediana', 'median'),
        ('desvio_padrão', 'std'),
        ('mínimo', 'min'),
        ('máximo', 'max'),
        ('contagem', 'count')
    ]).round(2)
    
    print(by_target_af)
    analyses['by_target_af'] = by_target_af
    
    # 2. Análise por país
    print(f"\n2️⃣  Por País:")
    by_country = df_valid.groupby(['country_code', 'target', 'af'])['hop_count'].agg([
        ('média', 'mean'),
        ('mediana', 'median'),
        ('contagem', 'count')
    ]).round(2)
    
    print(by_country.head(20))
    analyses['by_country'] = by_country
    
    # 3. Análise por continente
    print(f"\n3️⃣  Por Continente:")
    by_continent = df_valid.groupby(['continent', 'target', 'af'])['hop_count'].agg([
        ('média', 'mean'),
        ('mediana', 'median'),
        ('contagem', 'count')
    ]).round(2)
    
    print(by_continent)
    analyses['by_continent'] = by_continent
    
    # 4. Comparação IPv4 vs IPv6
    print(f"\n4️⃣  Comparação IPv4 vs IPv6:")
    ipv4_hops = df_valid[df_valid['af'] == 4].groupby('target')['hop_count'].mean()
    ipv6_hops = df_valid[df_valid['af'] == 6].groupby('target')['hop_count'].mean()
    
    comparison = pd.DataFrame({
        'IPv4_média': ipv4_hops,
        'IPv6_média': ipv6_hops,
        'diferença': ipv6_hops - ipv4_hops,
        'diferença_%': ((ipv6_hops - ipv4_hops) / ipv4_hops * 100)
    }).round(2)
    
    print(comparison)
    analyses['ipv4_vs_ipv6'] = comparison
    
    # 5. Série temporal (hops ao longo do tempo)
    df_valid['hour'] = pd.to_datetime(df_valid['datetime']).dt.floor('H')
    by_time = df_valid.groupby(['hour', 'target', 'af'])['hop_count'].mean().reset_index()
    analyses['time_series'] = by_time
    
    # 6. Análise de variação de rotas
    print(f"\n5️⃣  Variação de Rotas:")
    route_variation = df_valid.groupby(['probe_id', 'target', 'af'])['hop_count'].agg([
        ('média', 'mean'),
        ('desvio_padrão', 'std'),
        ('variação', lambda x: x.max() - x.min())
    ]).round(2)
    
    # Probes com maior variação
    high_variation = route_variation.nlargest(10, 'variação')
    print("Probes com maior variação de rota:")
    print(high_variation)
    analyses['route_variation'] = route_variation
    
    return analyses


def main():
    """Função principal para análise de hops."""
    print("=" * 60)
    print("ANÁLISE DE QUANTIDADE DE SALTOS")
    print("=" * 60)
    
    # Carrega resultados processados
    results_file = Path('data/processed/all_results.csv')
    
    if not results_file.exists():
        print(f"\n❌ Arquivo de resultados não encontrado!")
        print("Execute primeiro: python src/analysis/analyze_latency.py")
        return
    
    print(f"\n📂 Carregando resultados de: {results_file}")
    df = pd.read_csv(results_file)
    print(f"✅ {len(df)} resultados carregados")
    
    # Analisa hops
    analyses = analyze_hops(df)
    
    # Salva análises
    output_dir = Path('data/processed')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Salva DataFrames em CSV
    for name, data in analyses.items():
        if isinstance(data, pd.DataFrame):
            output_file = output_dir / f'hops_{name}.csv'
            data.to_csv(output_file)
            print(f"\n✅ Salvo: {output_file}")
    
    print(f"\n{'=' * 60}")
    print("ANÁLISE CONCLUÍDA")
    print(f"{'=' * 60}")
    print("Próximo passo:")
    print("  python src/visualization/generate_graphs.py")


if __name__ == "__main__":
    main()
