"""
Script para iniciar medições de traceroute no RIPE Atlas.

Cria medições IPv4 e IPv6 para todos os destinos configurados,
usando as probes selecionadas anteriormente.
"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.config_loader import ConfigLoader
from src.utils.atlas_client import AtlasClient


def load_selected_probes() -> list:
    """
    Carrega a lista de probes selecionadas.
    
    Returns:
        Lista de IDs das probes
    """
    probes_file = Path('data/processed/selected_probes.json')
    
    if not probes_file.exists():
        raise FileNotFoundError(
            "Arquivo de probes não encontrado!\n"
            "Execute primeiro: python src/measurements/select_probes.py"
        )
    
    with open(probes_file, 'r') as f:
        data = json.load(f)
    
    return [p['id'] for p in data['probes']]


def main():
    """Função principal para iniciar medições."""
    print("=" * 60)
    print("INICIAR MEDIÇÕES RIPE ATLAS")
    print("=" * 60)
    
    # Carrega configuração
    try:
        config = ConfigLoader()
    except Exception as e:
        print(f"\n❌ Erro ao carregar configuração: {e}")
        return
    
    # Carrega probes selecionadas
    try:
        probe_ids = load_selected_probes()
        print(f"\n✅ Carregadas {len(probe_ids)} probes")
    except Exception as e:
        print(f"\n❌ Erro ao carregar probes: {e}")
        return
    
    # Inicializa cliente
    client = AtlasClient(config.api_key)
    
    # Obtém configurações de medição
    targets = config.targets
    duration = config.measurement_duration
    interval = config.measurement_interval
    
    print(f"\nConfiguração das medições:")
    print(f"  Duração: {duration}s ({duration/3600:.1f} horas)")
    print(f"  Intervalo: {interval}s ({interval/60:.0f} minutos)")
    print(f"  Destinos: {len(targets)}")
    print(f"  Probes: {len(probe_ids)}")
    
    # Calcula número total de medições
    total_measurements = len(targets) * 2  # IPv4 + IPv6 para cada destino
    total_traceroutes = total_measurements * len(probe_ids) * (duration / interval)
    
    print(f"\nSerão criadas {total_measurements} medições")
    print(f"Total estimado de traceroutes: {total_traceroutes:.0f}")
    
    # Confirma com usuário
    response = input("\nDeseja continuar? (s/n): ")
    if response.lower() != 's':
        print("Operação cancelada.")
        return
    
    # Armazena IDs das medições criadas
    measurement_ids = []
    
    # Para cada destino, cria medições IPv4 e IPv6
    for target in targets:
        target_name = target['name']
        ipv4 = target['ipv4']
        ipv6 = target.get('ipv6')
        
        print(f"\n{'=' * 60}")
        print(f"DESTINO: {target_name}")
        print(f"{'=' * 60}")
        
        # Medição IPv4
        print(f"\n📡 Criando medição IPv4 para {target_name}...")
        msm_id_v4 = client.create_traceroute_measurement(
            target=ipv4,
            probe_ids=probe_ids,
            description=f"Traceroute IPv4 - {target_name}",
            af=4,
            protocol="ICMP",
            interval=interval,
            duration=duration
        )
        
        if msm_id_v4:
            measurement_ids.append({
                'id': msm_id_v4,
                'target': target_name,
                'ip': ipv4,
                'af': 4,
                'protocol': 'ICMP',
                'created_at': datetime.now().isoformat()
            })
        
        # Medição IPv6 (se disponível)
        if ipv6:
            print(f"\n📡 Criando medição IPv6 para {target_name}...")
            msm_id_v6 = client.create_traceroute_measurement(
                target=ipv6,
                probe_ids=probe_ids,
                description=f"Traceroute IPv6 - {target_name}",
                af=6,
                protocol="ICMP",
                interval=interval,
                duration=duration
            )
            
            if msm_id_v6:
                measurement_ids.append({
                    'id': msm_id_v6,
                    'target': target_name,
                    'ip': ipv6,
                    'af': 6,
                    'protocol': 'ICMP',
                    'created_at': datetime.now().isoformat()
                })
        else:
            print(f"⚠️  IPv6 não configurado para {target_name}")
    
    # Salva IDs das medições
    output_dir = Path('data/processed')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    measurements_file = output_dir / 'measurement_ids.json'
    with open(measurements_file, 'w', encoding='utf-8') as f:
        json.dump({
            'measurements': measurement_ids,
            'total': len(measurement_ids),
            'created_at': datetime.now().isoformat(),
            'duration_seconds': duration,
            'interval_seconds': interval
        }, f, indent=2, ensure_ascii=False)
    
    # Imprime resumo
    print(f"\n{'=' * 60}")
    print("RESUMO DAS MEDIÇÕES CRIADAS")
    print(f"{'=' * 60}")
    print(f"Total de medições: {len(measurement_ids)}")
    
    for msm in measurement_ids:
        print(f"\n{msm['target']} (IPv{msm['af']}):")
        print(f"  ID: {msm['id']}")
        print(f"  IP: {msm['ip']}")
        print(f"  URL: https://atlas.ripe.net/measurements/{msm['id']}/")
    
    print(f"\n✅ IDs salvos em: {measurements_file}")
    print(f"\n⏰ As medições estarão ativas por {duration/3600:.1f} horas")
    print(f"   Após esse período, execute: python src/measurements/fetch_results.py")


if __name__ == "__main__":
    main()
