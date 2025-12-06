"""
Cliente wrapper para a API do RIPE Atlas.
Fornece métodos simplificados para interagir com probes e medições.
"""

from ripe.atlas.cousteau import (
    Probe,
    ProbeRequest,
    Traceroute,
    AtlasCreateRequest,
    AtlasResultsRequest,
    AtlasLatestRequest,
    AtlasSource
)
from typing import List, Dict, Any, Optional
import time


class AtlasClient:
    """Cliente para interação com a API do RIPE Atlas."""
    
    def __init__(self, api_key: str):
        """
        Inicializa o cliente RIPE Atlas.
        
        Args:
            api_key: Chave de API do RIPE Atlas
        """
        self.api_key = api_key
    
    def find_probes(
        self,
        country_code: str,
        limit: int = 10,
        status: int = 1,  # 1 = Connected
        tags: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """
        Busca probes em um país específico.
        
        Args:
            country_code: Código do país (ISO 3166-1 alpha-2)
            limit: Número máximo de probes a retornar
            status: Status da probe (1=Connected, 2=Disconnected, 3=Abandoned)
            tags: Tags para filtrar probes (ex: ['system-ipv4-works', 'system-ipv6-works'])
            
        Returns:
            Lista de dicionários com informações das probes
        """
        filters = {
            'country_code': country_code,
            'status': status,
        }
        
        if tags:
            filters['tags'] = ','.join(tags)
        
        probes = ProbeRequest(**filters)
        
        results = []
        for probe in probes:
            results.append({
                'id': probe['id'],
                'country_code': probe['country_code'],
                'latitude': probe.get('latitude'),
                'longitude': probe.get('longitude'),
                'asn_v4': probe.get('asn_v4'),
                'asn_v6': probe.get('asn_v6'),
                'address_v4': probe.get('address_v4'),
                'address_v6': probe.get('address_v6'),
                'status': probe['status']['name'],
                'tags': probe.get('tags', [])
            })
            
            if len(results) >= limit:
                break
        
        return results
    
    def create_traceroute_measurement(
        self,
        target: str,
        probe_ids: List[int],
        description: str,
        af: int = 4,  # 4 para IPv4, 6 para IPv6
        protocol: str = "ICMP",
        interval: int = 3600,
        duration: int = 86400
    ) -> Optional[int]:
        """
        Cria uma medição de traceroute.
        
        Args:
            target: IP ou hostname do destino
            probe_ids: Lista de IDs das probes a usar
            description: Descrição da medição
            af: Address Family (4 para IPv4, 6 para IPv6)
            protocol: Protocolo (ICMP, UDP, TCP)
            interval: Intervalo entre medições em segundos
            duration: Duração total da medição em segundos
            
        Returns:
            ID da medição criada ou None se falhar
        """
        traceroute = Traceroute(
            af=af,
            target=target,
            description=description,
            protocol=protocol,
            interval=interval
        )
        
        source = AtlasCreateRequest(
            start_time=int(time.time()),
            stop_time=int(time.time()) + duration,
            key=self.api_key,
            measurements=[traceroute],
            sources=[AtlasSource(
                type="probes",
                value=",".join(map(str, probe_ids)),
                requested=len(probe_ids)
            )],
            is_oneoff=False
        )
        
        (is_success, response) = source.create()
        
        if is_success:
            measurement_id = response['measurements'][0]
            print(f"✅ Medição criada: ID {measurement_id}")
            print(f"   Destino: {target} (IPv{af})")
            print(f"   Probes: {len(probe_ids)}")
            print(f"   Duração: {duration}s, Intervalo: {interval}s")
            return measurement_id
        else:
            print(f"❌ Erro ao criar medição: {response}")
            return None
    
    def get_measurement_results(
        self,
        measurement_id: int,
        start: Optional[int] = None,
        stop: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Obtém resultados de uma medição.
        
        Args:
            measurement_id: ID da medição
            start: Timestamp de início (opcional)
            stop: Timestamp de fim (opcional)
            
        Returns:
            Lista de resultados da medição
        """
        kwargs = {
            "msm_id": measurement_id
        }
        
        if start:
            kwargs["start"] = start
        if stop:
            kwargs["stop"] = stop
        
        is_success, results = AtlasResultsRequest(**kwargs).create()
        
        if is_success:
            return results
        else:
            print(f"❌ Erro ao obter resultados: {results}")
            return []
    
    def get_latest_results(
        self,
        measurement_id: int,
        probe_ids: Optional[List[int]] = None
    ) -> List[Dict[str, Any]]:
        """
        Obtém os resultados mais recentes de uma medição.
        
        Args:
            measurement_id: ID da medição
            probe_ids: Lista de IDs de probes específicas (opcional)
            
        Returns:
            Lista de resultados mais recentes
        """
        kwargs = {
            "msm_id": measurement_id
        }
        
        if probe_ids:
            kwargs["probe_ids"] = probe_ids
        
        is_success, results = AtlasLatestRequest(**kwargs).create()
        
        if is_success:
            return results
        else:
            print(f"❌ Erro ao obter resultados: {results}")
            return []


# Teste básico quando executado diretamente
if __name__ == "__main__":
    import sys
    
    print("Este módulo requer uma API key válida para testes.")
    print("Para testar, configure config.yaml e execute:")
    print("  python src/measurements/select_probes.py")
