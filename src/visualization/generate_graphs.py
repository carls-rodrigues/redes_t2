"""
Script para gerar todos os gráficos de análise.

Gera gráficos de latência e quantidade de saltos, com comparações
IPv4 vs IPv6 e agregações por país e continente.
"""

import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.visualization.plot_helpers import (
    setup_plot_style,
    create_figure,
    save_figure,
    create_comparison_bar_plot,
    create_time_series_plot,
    COLORS
)


def generate_latency_graphs(data_dir: Path, output_dir: Path):
    """Gera gráficos de latência."""
    print("\n📊 Gerando gráficos de latência...")
    
    # 1. Latência ao longo do tempo por destino
    print("   1. Latência ao longo do tempo...")
    time_series = pd.read_csv(data_dir / 'latency_time_series.csv')
    time_series['hour'] = pd.to_datetime(time_series['hour'])
    
    for target in time_series['target'].unique():
        df_target = time_series[time_series['target'] == target]
        
        fig, ax = create_time_series_plot(
            data=df_target,
            x_col='hour',
            y_col='latency_ms',
            hue_col='af',
            title=f'Latência ao Longo do Tempo - {target}',
            xlabel='Hora',
            ylabel='Latência (ms)'
        )
        
        filepath = save_figure(fig, f'latency_time_{target.replace(" ", "_")}', output_dir)
        print(f"      ✅ {filepath.name}")
    
    # 2. Comparação IPv4 vs IPv6 por destino
    print("   2. Comparação IPv4 vs IPv6...")
    by_target_af = pd.read_csv(data_dir / 'latency_by_target_af.csv')
    by_target_af = by_target_af.reset_index() if 'target' not in by_target_af.columns else by_target_af
    
    fig, ax = create_comparison_bar_plot(
        data=by_target_af,
        x_col='target',
        y_col='média',
        hue_col='af',
        title='Latência Média: IPv4 vs IPv6',
        xlabel='Destino',
        ylabel='Latência Média (ms)'
    )
    
    filepath = save_figure(fig, 'latency_ipv4_vs_ipv6', output_dir)
    print(f"      ✅ {filepath.name}")
    
    # 3. Latência agregada por país
    print("   3. Latência por país...")
    by_country = pd.read_csv(data_dir / 'latency_by_country.csv')
    
    # Top 10 países com maior latência média
    top_countries = by_country.groupby('country_code')['média'].mean().nlargest(10)
    df_top = by_country[by_country['country_code'].isin(top_countries.index)]
    
    fig, ax = create_comparison_bar_plot(
        data=df_top,
        x_col='country_code',
        y_col='média',
        hue_col='af',
        title='Latência Média por País (Top 10)',
        xlabel='País',
        ylabel='Latência Média (ms)',
        figsize=(14, 6)
    )
    
    filepath = save_figure(fig, 'latency_by_country', output_dir)
    print(f"      ✅ {filepath.name}")
    
    # 4. Latência agregada por continente
    print("   4. Latência por continente...")
    by_continent = pd.read_csv(data_dir / 'latency_by_continent.csv')
    
    fig, ax = create_comparison_bar_plot(
        data=by_continent,
        x_col='continent',
        y_col='média',
        hue_col='af',
        title='Latência Média por Continente',
        xlabel='Continente',
        ylabel='Latência Média (ms)',
        figsize=(12, 6)
    )
    
    filepath = save_figure(fig, 'latency_by_continent', output_dir)
    print(f"      ✅ {filepath.name}")


def generate_hops_graphs(data_dir: Path, output_dir: Path):
    """Gera gráficos de quantidade de saltos."""
    print("\n📊 Gerando gráficos de quantidade de saltos...")
    
    # 1. Hops ao longo do tempo por destino
    print("   1. Hops ao longo do tempo...")
    time_series = pd.read_csv(data_dir / 'hops_time_series.csv')
    time_series['hour'] = pd.to_datetime(time_series['hour'])
    
    for target in time_series['target'].unique():
        df_target = time_series[time_series['target'] == target]
        
        fig, ax = create_time_series_plot(
            data=df_target,
            x_col='hour',
            y_col='hop_count',
            hue_col='af',
            title=f'Quantidade de Saltos ao Longo do Tempo - {target}',
            xlabel='Hora',
            ylabel='Número de Saltos'
        )
        
        filepath = save_figure(fig, f'hops_time_{target.replace(" ", "_")}', output_dir)
        print(f"      ✅ {filepath.name}")
    
    # 2. Comparação IPv4 vs IPv6 por destino
    print("   2. Comparação IPv4 vs IPv6...")
    by_target_af = pd.read_csv(data_dir / 'hops_by_target_af.csv')
    by_target_af = by_target_af.reset_index() if 'target' not in by_target_af.columns else by_target_af
    
    fig, ax = create_comparison_bar_plot(
        data=by_target_af,
        x_col='target',
        y_col='média',
        hue_col='af',
        title='Quantidade Média de Saltos: IPv4 vs IPv6',
        xlabel='Destino',
        ylabel='Número Médio de Saltos'
    )
    
    filepath = save_figure(fig, 'hops_ipv4_vs_ipv6', output_dir)
    print(f"      ✅ {filepath.name}")
    
    # 3. Hops agregados por país
    print("   3. Hops por país...")
    by_country = pd.read_csv(data_dir / 'hops_by_country.csv')
    
    # Top 10 países com maior número de saltos
    top_countries = by_country.groupby('country_code')['média'].mean().nlargest(10)
    df_top = by_country[by_country['country_code'].isin(top_countries.index)]
    
    fig, ax = create_comparison_bar_plot(
        data=df_top,
        x_col='country_code',
        y_col='média',
        hue_col='af',
        title='Quantidade Média de Saltos por País (Top 10)',
        xlabel='País',
        ylabel='Número Médio de Saltos',
        figsize=(14, 6)
    )
    
    filepath = save_figure(fig, 'hops_by_country', output_dir)
    print(f"      ✅ {filepath.name}")
    
    # 4. Hops agregados por continente
    print("   4. Hops por continente...")
    by_continent = pd.read_csv(data_dir / 'hops_by_continent.csv')
    
    fig, ax = create_comparison_bar_plot(
        data=by_continent,
        x_col='continent',
        y_col='média',
        hue_col='af',
        title='Quantidade Média de Saltos por Continente',
        xlabel='Continente',
        ylabel='Número Médio de Saltos',
        figsize=(12, 6)
    )
    
    filepath = save_figure(fig, 'hops_by_continent', output_dir)
    print(f"      ✅ {filepath.name}")


def main():
    """Função principal para geração de gráficos."""
    print("=" * 60)
    print("GERAÇÃO DE GRÁFICOS")
    print("=" * 60)
    
    # Configura estilo
    setup_plot_style()
    
    # Diretórios
    data_dir = Path('data/processed')
    output_dir = Path('output/graphs')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Verifica se os arquivos de análise existem
    required_files = [
        'latency_by_target_af.csv',
        'latency_by_country.csv',
        'latency_by_continent.csv',
        'latency_time_series.csv',
        'hops_by_target_af.csv',
        'hops_by_country.csv',
        'hops_by_continent.csv',
        'hops_time_series.csv'
    ]
    
    missing_files = [f for f in required_files if not (data_dir / f).exists()]
    
    if missing_files:
        print(f"\n❌ Arquivos de análise não encontrados:")
        for f in missing_files:
            print(f"   - {f}")
        print("\nExecute primeiro:")
        print("  python src/analysis/analyze_latency.py")
        print("  python src/analysis/analyze_hops.py")
        return
    
    # Gera gráficos
    try:
        generate_latency_graphs(data_dir, output_dir)
        generate_hops_graphs(data_dir, output_dir)
        
        print(f"\n{'=' * 60}")
        print("GRÁFICOS GERADOS COM SUCESSO")
        print(f"{'=' * 60}")
        print(f"Gráficos salvos em: {output_dir}")
        
        # Lista todos os gráficos gerados
        graphs = list(output_dir.glob('*.png'))
        print(f"\nTotal de gráficos: {len(graphs)}")
        
    except Exception as e:
        print(f"\n❌ Erro ao gerar gráficos: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
