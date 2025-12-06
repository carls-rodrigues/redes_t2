"""
Funções auxiliares para visualização de dados.
"""

import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional, List


# Configuração de estilo global
def setup_plot_style():
    """Configura o estilo padrão dos gráficos."""
    plt.style.use('seaborn-v0_8-darkgrid')
    sns.set_palette("husl")
    
    # Configurações de fonte
    plt.rcParams['font.size'] = 10
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.labelsize'] = 12
    plt.rcParams['xtick.labelsize'] = 10
    plt.rcParams['ytick.labelsize'] = 10
    plt.rcParams['legend.fontsize'] = 10
    plt.rcParams['figure.titlesize'] = 16


# Paleta de cores
COLORS = {
    'ipv4': '#3498db',  # Azul
    'ipv6': '#e74c3c',  # Vermelho
    'disney': '#113CCF',  # Azul Disney
    'apple': '#555555',  # Cinza (Apple)
    'spotify': '#1DB954',  # Verde Spotify
}


def get_target_color(target_name: str) -> str:
    """
    Retorna a cor associada a um destino.
    
    Args:
        target_name: Nome do destino
        
    Returns:
        Código de cor hexadecimal
    """
    target_lower = target_name.lower()
    
    if 'disney' in target_lower:
        return COLORS['disney']
    elif 'apple' in target_lower:
        return COLORS['apple']
    elif 'spotify' in target_lower:
        return COLORS['spotify']
    else:
        return '#95a5a6'  # Cinza padrão


def get_af_color(af: int) -> str:
    """
    Retorna a cor associada a um address family.
    
    Args:
        af: Address family (4 ou 6)
        
    Returns:
        Código de cor hexadecimal
    """
    return COLORS['ipv4'] if af == 4 else COLORS['ipv6']


def create_figure(
    figsize: tuple = (12, 8),
    title: Optional[str] = None,
    dpi: int = 300
) -> tuple:
    """
    Cria uma figura com configurações padrão.
    
    Args:
        figsize: Tamanho da figura (largura, altura)
        title: Título da figura
        dpi: Resolução da imagem
        
    Returns:
        Tupla (fig, ax)
    """
    fig, ax = plt.subplots(figsize=figsize, dpi=dpi)
    
    if title:
        fig.suptitle(title, fontsize=16, fontweight='bold')
    
    return fig, ax


def save_figure(
    fig,
    filename: str,
    output_dir: str = 'output/graphs',
    tight: bool = True
):
    """
    Salva uma figura em arquivo.
    
    Args:
        fig: Figura matplotlib
        filename: Nome do arquivo (sem extensão)
        output_dir: Diretório de saída
        tight: Se True, usa bbox_inches='tight'
    """
    from pathlib import Path
    
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    filepath = output_path / f"{filename}.png"
    
    if tight:
        fig.savefig(filepath, bbox_inches='tight', dpi=300)
    else:
        fig.savefig(filepath, dpi=300)
    
    plt.close(fig)
    
    return filepath


def format_time_axis(ax, rotation: int = 45):
    """
    Formata o eixo X para timestamps.
    
    Args:
        ax: Eixo matplotlib
        rotation: Rotação dos labels
    """
    ax.tick_params(axis='x', rotation=rotation)
    ax.grid(True, alpha=0.3)


def add_ipv4_ipv6_legend(ax):
    """
    Adiciona legenda padrão para IPv4 vs IPv6.
    
    Args:
        ax: Eixo matplotlib
    """
    from matplotlib.patches import Patch
    
    legend_elements = [
        Patch(facecolor=COLORS['ipv4'], label='IPv4'),
        Patch(facecolor=COLORS['ipv6'], label='IPv6')
    ]
    
    ax.legend(handles=legend_elements, loc='best')


def create_comparison_bar_plot(
    data,
    x_col: str,
    y_col: str,
    hue_col: str,
    title: str,
    xlabel: str,
    ylabel: str,
    figsize: tuple = (12, 6)
):
    """
    Cria um gráfico de barras para comparação.
    
    Args:
        data: DataFrame com os dados
        x_col: Coluna para eixo X
        y_col: Coluna para eixo Y
        hue_col: Coluna para agrupamento (cores)
        title: Título do gráfico
        xlabel: Label do eixo X
        ylabel: Label do eixo Y
        figsize: Tamanho da figura
        
    Returns:
        Tupla (fig, ax)
    """
    fig, ax = create_figure(figsize=figsize, title=title)
    
    # Define cores baseadas no hue
    if hue_col == 'af':
        palette = {4: COLORS['ipv4'], 6: COLORS['ipv6']}
    else:
        palette = None
    
    sns.barplot(
        data=data,
        x=x_col,
        y=y_col,
        hue=hue_col,
        ax=ax,
        palette=palette
    )
    
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3, axis='y')
    
    return fig, ax


def create_time_series_plot(
    data,
    x_col: str,
    y_col: str,
    hue_col: str,
    title: str,
    xlabel: str,
    ylabel: str,
    figsize: tuple = (14, 6)
):
    """
    Cria um gráfico de série temporal.
    
    Args:
        data: DataFrame com os dados
        x_col: Coluna para eixo X (tempo)
        y_col: Coluna para eixo Y
        hue_col: Coluna para agrupamento (linhas diferentes)
        title: Título do gráfico
        xlabel: Label do eixo X
        ylabel: Label do eixo Y
        figsize: Tamanho da figura
        
    Returns:
        Tupla (fig, ax)
    """
    fig, ax = create_figure(figsize=figsize, title=title)
    
    # Define cores baseadas no hue
    if hue_col == 'af':
        palette = {4: COLORS['ipv4'], 6: COLORS['ipv6']}
    else:
        palette = None
    
    sns.lineplot(
        data=data,
        x=x_col,
        y=y_col,
        hue=hue_col,
        ax=ax,
        palette=palette,
        marker='o',
        markersize=4
    )
    
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    format_time_axis(ax)
    
    return fig, ax
