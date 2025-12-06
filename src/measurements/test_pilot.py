"""
Script de TESTE PILOTO para validar configuração antes de iniciar medições de 24h.

⚠️ IMPORTANTE: Execute este script ANTES de start_measurements.py!

Este script cria medições one-off (executam apenas UMA vez) para validar:
- API key está funcionando
- Probes estão acessíveis
- Destinos respondem a traceroute
- Configuração está correta

Custo estimado: ~50 créditos (vs ~300k para medições completas)
"""

import sys
import json
from pathlib import Path
from datetime import datetime
import time

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.config_loader import ConfigLoader
from src.utils.atlas_client import AtlasClient
from ripe.atlas.cousteau import (
    Traceroute,
    AtlasCreateRequest,
    AtlasSource
)


def create_test_measurement(
    client: AtlasClient,
    target: str,
    probe_id: int,
    description: str,
    af: int = 4
) -> int:
    """
    Cria uma medição de teste (one-off).
    
    Args:
        client: Cliente RIPE Atlas
        target: IP ou hostname do destino
        probe_id: ID de UMA probe para teste
        description: Descrição da medição
        af: Address Family (4 para IPv4, 6 para IPv6)
        
    Returns:
        ID da medição criada ou None se falhar
    """
    traceroute = Traceroute(
        af=af,
        target=target,
        description=f"[TESTE PILOTO] {description}",
        protocol="ICMP",
    )
    
    source = AtlasCreateRequest(
        start_time=int(time.time()),
        key=client.api_key,
        measurements=[traceroute],
        sources=[AtlasSource(
            type="probes",
            value=str(probe_id),
            requested=1
        )],
        is_oneoff=True  # ⚠️ CRÍTICO: Executa apenas UMA vez
    )
    
    (is_success, response) = source.create()
    
    if is_success:
        measurement_id = response['measurements'][0]
        return measurement_id
    else:
        print(f"❌ Erro: {response}")
        return None


def main():
    """Função principal para teste piloto."""
    print("=" * 70)
    print("🧪 TESTE PILOTO - VALIDAÇÃO DE CONFIGURAÇÃO")
    print("=" * 70)
    print("\n⚠️  Este script cria medições ONE-OFF (executam apenas UMA vez)")
    print("   Custo estimado: ~50 créditos")
    print("   Objetivo: Validar configuração antes das medições de 24h\n")
    
    # Carrega configuração
    try:
        config = ConfigLoader()
        print("✅ Configuração carregada")
    except Exception as e:
        print(f"\n❌ Erro ao carregar configuração: {e}")
        return
    
    # Inicializa cliente
    client = AtlasClient(config.api_key)
    print("✅ Cliente RIPE Atlas inicializado")
    
    # Busca UMA probe de teste
    print("\n🔍 Buscando probe de teste...")
    test_country = "BR"  # Brasil como exemplo
    probes = client.find_probes(
        country_code=test_country,
        limit=1,
        status=1,
        tags=['system-ipv4-works']
    )
    
    if not probes:
        print(f"❌ Nenhuma probe encontrada em {test_country}")
        print("   Tente outro país ou verifique sua conexão")
        return
    
    test_probe = probes[0]
    print(f"✅ Probe de teste selecionada:")
    print(f"   ID: {test_probe['id']}")
    print(f"   País: {test_probe['country_code']}")
    print(f"   IPv4: {test_probe.get('address_v4', 'N/A')}")
    print(f"   IPv6: {test_probe.get('address_v6', 'N/A')}")
    
    # Obtém targets
    targets = config.targets
    
    if not targets:
        print("\n❌ Nenhum destino configurado em config.yaml")
        return
    
    print(f"\n📡 Criando medições de teste...")
    print(f"   Destinos: {len(targets)}")
    print(f"   Probe: 1 (ID {test_probe['id']})")
    print(f"   Tipo: ONE-OFF (executa apenas 1 vez)")
    
    # Confirma com usuário
    response = input("\n⚠️  Deseja continuar? (s/n): ")
    if response.lower() != 's':
        print("Operação cancelada.")
        return
    
    # Armazena IDs das medições de teste
    test_measurements = []
    
    # Para cada destino, cria medição de teste IPv4
    for target in targets:
        target_name = target['name']
        ipv4 = target['ipv4']
        ipv6 = target.get('ipv6')
        
        print(f"\n{'=' * 70}")
        print(f"🎯 TESTANDO: {target_name}")
        print(f"{'=' * 70}")
        
        # Teste IPv4
        print(f"\n📡 Criando medição de teste IPv4...")
        msm_id_v4 = create_test_measurement(
            client=client,
            target=ipv4,
            probe_id=test_probe['id'],
            description=f"{target_name} IPv4",
            af=4
        )
        
        if msm_id_v4:
            print(f"✅ Medição criada: ID {msm_id_v4}")
            print(f"   URL: https://atlas.ripe.net/measurements/{msm_id_v4}/")
            test_measurements.append({
                'id': msm_id_v4,
                'target': target_name,
                'ip': ipv4,
                'af': 4,
                'probe_id': test_probe['id'],
                'created_at': datetime.now().isoformat()
            })
        
        # Teste IPv6 (se disponível e probe suporta)
        if ipv6 and test_probe.get('address_v6'):
            print(f"\n📡 Criando medição de teste IPv6...")
            msm_id_v6 = create_test_measurement(
                client=client,
                target=ipv6,
                probe_id=test_probe['id'],
                description=f"{target_name} IPv6",
                af=6
            )
            
            if msm_id_v6:
                print(f"✅ Medição criada: ID {msm_id_v6}")
                print(f"   URL: https://atlas.ripe.net/measurements/{msm_id_v6}/")
                test_measurements.append({
                    'id': msm_id_v6,
                    'target': target_name,
                    'ip': ipv6,
                    'af': 6,
                    'probe_id': test_probe['id'],
                    'created_at': datetime.now().isoformat()
                })
        elif ipv6:
            print(f"⚠️  IPv6 configurado mas probe não suporta")
        else:
            print(f"⚠️  IPv6 não configurado para {target_name}")
    
    # Salva IDs das medições de teste
    output_dir = Path('data/processed')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    test_file = output_dir / 'test_pilot_measurements.json'
    with open(test_file, 'w', encoding='utf-8') as f:
        json.dump({
            'measurements': test_measurements,
            'total': len(test_measurements),
            'created_at': datetime.now().isoformat(),
            'probe_id': test_probe['id'],
            'is_test': True
        }, f, indent=2, ensure_ascii=False)
    
    # Imprime resumo
    print(f"\n{'=' * 70}")
    print("✅ TESTE PILOTO CONCLUÍDO")
    print(f"{'=' * 70}")
    print(f"\nMedições de teste criadas: {len(test_measurements)}")
    
    for msm in test_measurements:
        print(f"\n{msm['target']} (IPv{msm['af']}):")
        print(f"  ID: {msm['id']}")
        print(f"  IP: {msm['ip']}")
        print(f"  URL: https://atlas.ripe.net/measurements/{msm['id']}/")
    
    print(f"\n✅ IDs salvos em: {test_file}")
    
    # Instruções
    print(f"\n{'=' * 70}")
    print("📋 PRÓXIMOS PASSOS")
    print(f"{'=' * 70}")
    print("\n1. ⏰ AGUARDE 2-5 MINUTOS para as medições completarem")
    print("\n2. 🌐 VERIFIQUE OS RESULTADOS no site do RIPE Atlas:")
    print("   Acesse as URLs acima e verifique se:")
    print("   - As medições foram executadas")
    print("   - Os traceroutes chegaram aos destinos")
    print("   - Os dados estão corretos")
    
    print("\n3. ✅ SE TUDO ESTIVER OK:")
    print("   Execute: python src/measurements/start_measurements.py")
    print("   (Este script criará as medições de 24h)")
    
    print("\n4. ❌ SE HOUVER PROBLEMAS:")
    print("   - Verifique os IPs em config.yaml")
    print("   - Teste manualmente: traceroute <ip>")
    print("   - Considere destinos alternativos")
    print("   - Verifique se os serviços bloqueiam ICMP")
    
    print("\n5. 🔍 PARA VER OS RESULTADOS DO TESTE:")
    print("   Execute: python src/measurements/fetch_test_results.py")
    
    print(f"\n{'=' * 70}")
    print("⚠️  LEMBRE-SE: Estas são medições ONE-OFF (executam apenas 1 vez)")
    print("   Custo: ~50 créditos vs ~300k para medições completas de 24h")
    print(f"{'=' * 70}\n")


if __name__ == "__main__":
    main()
