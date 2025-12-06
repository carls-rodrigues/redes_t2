"""
Script para buscar e validar resultados do teste piloto.

Execute este script após aguardar 2-5 minutos da execução do test_pilot.py
"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.config_loader import ConfigLoader
from src.utils.atlas_client import AtlasClient
from src.utils.data_processor import DataProcessor


def main():
    """Função principal para buscar resultados do teste."""
    print("=" * 70)
    print("🔍 BUSCAR RESULTADOS DO TESTE PILOTO")
    print("=" * 70)
    
    # Carrega IDs das medições de teste
    test_file = Path('data/processed/test_pilot_measurements.json')
    
    if not test_file.exists():
        print(f"\n❌ Arquivo de teste não encontrado!")
        print("Execute primeiro: python src/measurements/test_pilot.py")
        return
    
    with open(test_file, 'r') as f:
        test_data = json.load(f)
    
    measurements = test_data['measurements']
    print(f"\n✅ Carregadas {len(measurements)} medições de teste")
    
    # Carrega configuração
    try:
        config = ConfigLoader()
    except Exception as e:
        print(f"\n❌ Erro ao carregar configuração: {e}")
        return
    
    # Inicializa cliente
    client = AtlasClient(config.api_key)
    
    # Para cada medição, busca resultados
    print(f"\n{'=' * 70}")
    print("RESULTADOS DAS MEDIÇÕES DE TESTE")
    print(f"{'=' * 70}\n")
    
    all_success = True
    results_summary = []
    
    for msm in measurements:
        msm_id = msm['id']
        target = msm['target']
        af = msm['af']
        ip = msm['ip']
        
        print(f"{'=' * 70}")
        print(f"📊 {target} (IPv{af})")
        print(f"{'=' * 70}")
        print(f"ID: {msm_id}")
        print(f"IP: {ip}")
        print(f"URL: https://atlas.ripe.net/measurements/{msm_id}/")
        
        try:
            # Busca resultados
            results = client.get_latest_results(msm_id)
            
            if not results:
                print("❌ Nenhum resultado disponível ainda")
                print("   Aguarde mais alguns minutos e tente novamente")
                all_success = False
                results_summary.append({
                    'target': target,
                    'af': af,
                    'status': 'no_results',
                    'reached_destination': False
                })
                continue
            
            # Processa primeiro resultado
            result = results[0]
            parsed = DataProcessor.parse_traceroute_result(result)
            
            print(f"\n✅ Resultado obtido:")
            print(f"   Latência: {parsed['latency_ms']} ms")
            print(f"   Hops: {parsed['hop_count']}")
            print(f"   Destino alcançado: {'✅ SIM' if parsed['destination_reached'] else '❌ NÃO'}")
            
            if not parsed['destination_reached']:
                print(f"\n   ⚠️  ATENÇÃO: Traceroute NÃO chegou ao destino!")
                print(f"   Isso pode indicar:")
                print(f"   - IP incorreto")
                print(f"   - Servidor bloqueia ICMP")
                print(f"   - Firewall no caminho")
                print(f"   Considere usar outro destino ou verificar o IP")
                all_success = False
            
            results_summary.append({
                'target': target,
                'af': af,
                'status': 'success',
                'latency_ms': parsed['latency_ms'],
                'hop_count': parsed['hop_count'],
                'reached_destination': parsed['destination_reached']
            })
            
        except Exception as e:
            print(f"❌ Erro ao buscar resultados: {e}")
            all_success = False
            results_summary.append({
                'target': target,
                'af': af,
                'status': 'error',
                'reached_destination': False
            })
        
        print()
    
    # Resumo final
    print(f"{'=' * 70}")
    print("📋 RESUMO DO TESTE PILOTO")
    print(f"{'=' * 70}\n")
    
    for summary in results_summary:
        status_icon = "✅" if summary.get('reached_destination') else "❌"
        print(f"{status_icon} {summary['target']} IPv{summary['af']}")
        if summary['status'] == 'success':
            print(f"   Latência: {summary.get('latency_ms', 'N/A')} ms")
            print(f"   Hops: {summary.get('hop_count', 'N/A')}")
    
    print(f"\n{'=' * 70}")
    
    if all_success and all(s.get('reached_destination') for s in results_summary):
        print("✅ TESTE PILOTO BEM-SUCEDIDO!")
        print(f"{'=' * 70}")
        print("\n🎉 Todos os destinos responderam corretamente!")
        print("\n📋 PRÓXIMO PASSO:")
        print("   Execute: python src/measurements/start_measurements.py")
        print("   (Isso criará as medições de 24 horas)")
    else:
        print("⚠️  TESTE PILOTO COM PROBLEMAS")
        print(f"{'=' * 70}")
        print("\n❌ Alguns destinos não responderam corretamente")
        print("\n📋 AÇÕES RECOMENDADAS:")
        print("   1. Verifique os IPs em config.yaml")
        print("   2. Teste manualmente: traceroute <ip>")
        print("   3. Considere destinos alternativos")
        print("   4. Execute o teste novamente: python src/measurements/test_pilot.py")
        print("\n⚠️  NÃO execute start_measurements.py até resolver os problemas!")
    
    print()


if __name__ == "__main__":
    main()
