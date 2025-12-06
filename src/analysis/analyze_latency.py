"""
Script para análise de latência dos resultados de traceroute.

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


def load_probe_metadata() -> dict:
    """Carrega metadados das probes selecionadas."""
    probes_file = Path('data/processed/selected_probes.json')
    
    with open(probes_file, 'r') as f:
        data = json.load(f)
    
    # Cria dicionário de metadados indexado por probe_id
    metadata = {}
    for probe in data['probes']:
        metadata[probe['id']] = {
            'country_code': probe['country_code'],
            'continent': probe['continent'],
            'has_ipv6': probe['has_ipv6']
        }
    
    return metadata


def load_all_results() -> pd.DataFrame:
    """
    Carrega todos os resultados de medições.
    
    Returns:
        DataFrame com todos os resultados processados
    """
    raw_dir = Path('data/raw')
    
    if not raw_dir.exists():
        raise FileNotFoundError(
            "Diretório de dados brutos não encontrado!\n"
            "Execute primeiro: python src/measurements/fetch_results.py"
        )
    
    # Carrega metadados das probes
    probe_metadata = load_probe_metadata()
    
    # Lista todos os arquivos JSON
    json_files = list(raw_dir.glob('msm_*.json'))
    
    if not json_files:
        raise FileNotFoundError("Nenhum arquivo de resultado encontrado!")
    
    print(f"📂 Encontrados {len(json_files)} arquivos de resultados")
    
    all_dfs = []
    
    for json_file in json_files:
        # Extrai informações do nome do arquivo
        # Formato: msm_{id}_{target}_ipv{4|6}.json
        parts = json_file.stem.split('_')
        msm_id = int(parts[1])
        target = '_'.join(parts[2:-1])
        
        print(f"   Processando: {json_file.name}")
        
        with open(json_file, 'r') as f:
            results = json.load(f)
        
        if results:
            df = DataProcessor.results_to_dataframe(results, probe_metadata)
            df['target'] = target
            df['measurement_id'] = msm_id
            all_dfs.append(df)
    
    # Concatena todos os DataFrames
    combined_df = pd.concat(all_dfs, ignore_index=True)
    
    print(f"✅ Total de {len(combined_df)} resultados carregados")
    
    return combined_df


def analyze_latency(df: pd.DataFrame) -> dict:
    """
    Analisa latência dos resultados.
    
    Args:
        df: DataFrame com resultados
        
    Returns:
        Dicionário com análises
    """
    analyses = {}
    
    # Remove resultados sem latência
    df_valid = df[df['latency_ms'].notna()].copy()
    
    print(f"\n📊 Análise de Latência")
    print(f"   Resultados válidos: {len(df_valid)}/{len(df)}")
    
    # 1. Análise por destino e protocolo (IPv4 vs IPv6)
    print(f"\n1️⃣  Por Destino e Protocolo:")
    by_target_af = df_valid.groupby(['target', 'af'])['latency_ms'].agg([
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
    by_country = df_valid.groupby(['country_code', 'target', 'af'])['latency_ms'].agg([
        ('média', 'mean'),
        ('mediana', 'median'),
        ('contagem', 'count')
    ]).round(2)
    
    print(by_country.head(20))
    analyses['by_country'] = by_country
    
    # 3. Análise por continente
    print(f"\n3️⃣  Por Continente:")
    by_continent = df_valid.groupby(['continent', 'target', 'af'])['latency_ms'].agg([
        ('média', 'mean'),
        ('mediana', 'median'),
        ('contagem', 'count')
    ]).round(2)
    
    print(by_continent)
    analyses['by_continent'] = by_continent
    
    # 4. Comparação IPv4 vs IPv6
    print(f"\n4️⃣  Comparação IPv4 vs IPv6:")
    ipv4_latency = df_valid[df_valid['af'] == 4].groupby('target')['latency_ms'].mean()
    ipv6_latency = df_valid[df_valid['af'] == 6].groupby('target')['latency_ms'].mean()
    
    comparison = pd.DataFrame({
        'IPv4_média': ipv4_latency,
        'IPv6_média': ipv6_latency,
        'diferença': ipv6_latency - ipv4_latency,
        'diferença_%': ((ipv6_latency - ipv4_latency) / ipv4_latency * 100)
    }).round(2)
    
    print(comparison)
    analyses['ipv4_vs_ipv6'] = comparison
    
    # 5. Série temporal (latência ao longo do tempo)
    df_valid['hour'] = pd.to_datetime(df_valid['datetime']).dt.floor('H')
    by_time = df_valid.groupby(['hour', 'target', 'af'])['latency_ms'].mean().reset_index()
    analyses['time_series'] = by_time
    
    return analyses


def main():
    """Função principal para análise de latência."""
    print("=" * 60)
    print("ANÁLISE DE LATÊNCIA")
    print("=" * 60)
    
    # Carrega todos os resultados
    try:
        df = load_all_results()
    except Exception as e:
        print(f"\n❌ Erro ao carregar resultados: {e}")
        return
    
    # Analisa latência
    analyses = analyze_latency(df)
    
    # Salva análises
    output_dir = Path('data/processed')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Salva DataFrames em CSV
    for name, data in analyses.items():
        if isinstance(data, pd.DataFrame):
            output_file = output_dir / f'latency_{name}.csv'
            data.to_csv(output_file)
            print(f"\n✅ Salvo: {output_file}")
    
    # Salva também o DataFrame completo
    df_file = output_dir / 'all_results.csv'
    df.to_csv(df_file, index=False)
    print(f"✅ Salvo: {df_file}")
    
    print(f"\n{'=' * 60}")
    print("ANÁLISE CONCLUÍDA")
    print(f"{'=' * 60}")
    print("Próximo passo:")
    print("  python src/analysis/analyze_hops.py")


if __name__ == "__main__":
    main()
