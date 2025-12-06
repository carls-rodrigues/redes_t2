"""
Script para selecionar probes do RIPE Atlas seguindo os critérios do trabalho.

Critérios:
- 45 probes no total
- 5 continentes
- 3 países por continente
- 3 probes por país
- Probes devem suportar IPv4 e IPv6
"""

import sys
import json
from pathlib import Path

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.config_loader import ConfigLoader
from src.utils.atlas_client import AtlasClient


# Mapeamento de código de país para continente
COUNTRY_TO_CONTINENT = {
    # Europe
    'DE': 'Europe', 'FR': 'Europe', 'NL': 'Europe',
    'GB': 'Europe', 'IT': 'Europe', 'ES': 'Europe',
    'SE': 'Europe', 'PL': 'Europe', 'CH': 'Europe',
    
    # Asia
    'JP': 'Asia', 'SG': 'Asia', 'IN': 'Asia',
    'CN': 'Asia', 'KR': 'Asia', 'HK': 'Asia',
    'TH': 'Asia', 'ID': 'Asia', 'MY': 'Asia',
    
    # North America
    'US': 'North America', 'CA': 'North America', 'MX': 'North America',
    
    # South America
    'BR': 'South America', 'AR': 'South America', 'CL': 'South America',
    'CO': 'South America', 'PE': 'South America', 'UY': 'South America',
    
    # Oceania
    'AU': 'Oceania', 'NZ': 'Oceania', 'FJ': 'Oceania',
    'PG': 'Oceania', 'NC': 'Oceania', 'PF': 'Oceania',
    
    # Africa
    'ZA': 'Africa', 'EG': 'Africa', 'KE': 'Africa',
    'NG': 'Africa', 'MA': 'Africa', 'TN': 'Africa',
}


def select_probes_for_country(
    client: AtlasClient,
    country_code: str,
    num_probes: int = 3
) -> list:
    """
    Seleciona probes para um país específico.
    
    Args:
        client: Cliente RIPE Atlas
        country_code: Código do país
        num_probes: Número de probes a selecionar
        
    Returns:
        Lista de probes selecionadas
    """
    print(f"\n🔍 Buscando probes em {country_code}...")
    
    # Busca probes que suportam IPv4 e IPv6
    probes = client.find_probes(
        country_code=country_code,
        limit=num_probes * 3,  # Busca mais para ter opções
        status=1,  # Connected
        tags=['system-ipv4-works', 'system-ipv6-works']
    )
    
    if not probes:
        print(f"⚠️  Nenhuma probe encontrada em {country_code} com IPv4 e IPv6")
        # Tenta sem o requisito de IPv6
        probes = client.find_probes(
            country_code=country_code,
            limit=num_probes * 3,
            status=1,
            tags=['system-ipv4-works']
        )
    
    # Filtra probes que têm tanto IPv4 quanto IPv6
    ipv4_ipv6_probes = [
        p for p in probes
        if p.get('address_v4') and p.get('address_v6')
    ]
    
    # Se não houver probes com ambos, usa as que têm pelo menos IPv4
    if not ipv4_ipv6_probes:
        ipv4_ipv6_probes = [p for p in probes if p.get('address_v4')]
    
    selected = ipv4_ipv6_probes[:num_probes]
    
    print(f"✅ Selecionadas {len(selected)} probes em {country_code}")
    for probe in selected:
        ipv6_status = "✓" if probe.get('address_v6') else "✗"
        print(f"   - Probe {probe['id']}: IPv4 ✓, IPv6 {ipv6_status}")
    
    return selected


def main():
    """Função principal para seleção de probes."""
    print("=" * 60)
    print("SELEÇÃO DE PROBES RIPE ATLAS")
    print("=" * 60)
    
    # Carrega configuração
    try:
        config = ConfigLoader()
    except Exception as e:
        print(f"\n❌ Erro ao carregar configuração: {e}")
        return
    
    # Inicializa cliente
    client = AtlasClient(config.api_key)
    
    # Obtém seleção de países por continente
    probe_selection = config.probe_selection
    
    all_selected_probes = {}
    summary = {
        'total_probes': 0,
        'continents': {},
        'probes': []
    }
    
    # Para cada continente e país, seleciona probes
    for continent, countries in probe_selection.items():
        print(f"\n{'=' * 60}")
        print(f"CONTINENTE: {continent}")
        print(f"{'=' * 60}")
        
        continent_probes = []
        
        for country_code in countries:
            probes = select_probes_for_country(client, country_code, num_probes=3)
            
            for probe in probes:
                probe_info = {
                    'id': probe['id'],
                    'country_code': country_code,
                    'continent': continent,
                    'latitude': probe.get('latitude'),
                    'longitude': probe.get('longitude'),
                    'asn_v4': probe.get('asn_v4'),
                    'asn_v6': probe.get('asn_v6'),
                    'has_ipv4': bool(probe.get('address_v4')),
                    'has_ipv6': bool(probe.get('address_v6')),
                }
                
                continent_probes.append(probe_info)
                summary['probes'].append(probe_info)
        
        summary['continents'][continent] = {
            'countries': countries,
            'probe_count': len(continent_probes)
        }
        summary['total_probes'] += len(continent_probes)
    
    # Salva resultados
    output_dir = Path('data/processed')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = output_dir / 'selected_probes.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    
    # Imprime resumo
    print(f"\n{'=' * 60}")
    print("RESUMO DA SELEÇÃO")
    print(f"{'=' * 60}")
    print(f"Total de probes selecionadas: {summary['total_probes']}")
    print(f"Continentes: {len(summary['continents'])}")
    
    for continent, info in summary['continents'].items():
        print(f"\n{continent}:")
        print(f"  Países: {', '.join(info['countries'])}")
        print(f"  Probes: {info['probe_count']}")
    
    # Conta probes com IPv6
    ipv6_count = sum(1 for p in summary['probes'] if p['has_ipv6'])
    print(f"\nProbes com suporte IPv6: {ipv6_count}/{summary['total_probes']}")
    
    print(f"\n✅ Resultados salvos em: {output_file}")
    
    # Salva também lista simples de IDs
    probe_ids = [p['id'] for p in summary['probes']]
    ids_file = output_dir / 'probe_ids.txt'
    with open(ids_file, 'w') as f:
        f.write('\n'.join(map(str, probe_ids)))
    
    print(f"✅ Lista de IDs salva em: {ids_file}")


if __name__ == "__main__":
    main()
