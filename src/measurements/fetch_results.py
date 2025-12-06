"""
Script para coletar resultados das medições do RIPE Atlas.

Busca todos os resultados das medições criadas e salva em arquivos JSON.
"""

import sys
import json
from pathlib import Path
from datetime import datetime
from tqdm import tqdm

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.config_loader import ConfigLoader
from src.utils.atlas_client import AtlasClient


def load_measurement_ids() -> list:
    """
    Carrega os IDs das medições criadas.
    
    Returns:
        Lista de dicionários com informações das medições
    """
    measurements_file = Path('data/processed/measurement_ids.json')
    
    if not measurements_file.exists():
        raise FileNotFoundError(
            "Arquivo de medições não encontrado!\n"
            "Execute primeiro: python src/measurements/start_measurements.py"
        )
    
    with open(measurements_file, 'r') as f:
        data = json.load(f)
    
    return data['measurements']


def main():
    """Função principal para coletar resultados."""
    print("=" * 60)
    print("COLETAR RESULTADOS DAS MEDIÇÕES")
    print("=" * 60)
    
    # Carrega configuração
    try:
        config = ConfigLoader()
    except Exception as e:
        print(f"\n❌ Erro ao carregar configuração: {e}")
        return
    
    # Carrega IDs das medições
    try:
        measurements = load_measurement_ids()
        print(f"\n✅ Carregadas {len(measurements)} medições")
    except Exception as e:
        print(f"\n❌ Erro ao carregar medições: {e}")
        return
    
    # Inicializa cliente
    client = AtlasClient(config.api_key)
    
    # Diretório para salvar resultados
    output_dir = Path('data/raw')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Estatísticas
    stats = {
        'total_measurements': len(measurements),
        'successful': 0,
        'failed': 0,
        'total_results': 0,
        'collected_at': datetime.now().isoformat()
    }
    
    # Para cada medição, busca resultados
    print(f"\n{'=' * 60}")
    print("COLETANDO RESULTADOS")
    print(f"{'=' * 60}\n")
    
    for msm in tqdm(measurements, desc="Medições"):
        msm_id = msm['id']
        target = msm['target']
        af = msm['af']
        
        try:
            # Busca resultados
            results = client.get_measurement_results(msm_id)
            
            if results:
                # Salva resultados em arquivo JSON
                filename = f"msm_{msm_id}_{target.replace(' ', '_')}_ipv{af}.json"
                output_file = output_dir / filename
                
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(results, f, indent=2)
                
                stats['successful'] += 1
                stats['total_results'] += len(results)
                
                tqdm.write(f"✅ {target} IPv{af}: {len(results)} resultados")
            else:
                stats['failed'] += 1
                tqdm.write(f"⚠️  {target} IPv{af}: Nenhum resultado")
        
        except Exception as e:
            stats['failed'] += 1
            tqdm.write(f"❌ {target} IPv{af}: Erro - {e}")
    
    # Salva estatísticas
    stats_file = output_dir / 'collection_stats.json'
    with open(stats_file, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2)
    
    # Imprime resumo
    print(f"\n{'=' * 60}")
    print("RESUMO DA COLETA")
    print(f"{'=' * 60}")
    print(f"Medições processadas: {stats['total_measurements']}")
    print(f"Sucesso: {stats['successful']}")
    print(f"Falhas: {stats['failed']}")
    print(f"Total de resultados: {stats['total_results']}")
    print(f"\n✅ Resultados salvos em: {output_dir}")
    print(f"✅ Estatísticas salvas em: {stats_file}")
    
    # Próximos passos
    print(f"\n{'=' * 60}")
    print("PRÓXIMOS PASSOS")
    print(f"{'=' * 60}")
    print("1. Analisar latência:")
    print("   python src/analysis/analyze_latency.py")
    print("\n2. Analisar quantidade de saltos:")
    print("   python src/analysis/analyze_hops.py")
    print("\n3. Gerar gráficos:")
    print("   python src/visualization/generate_graphs.py")


if __name__ == "__main__":
    main()
