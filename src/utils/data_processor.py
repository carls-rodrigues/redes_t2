"""
Processador de dados de traceroute do RIPE Atlas.
Extrai métricas relevantes dos resultados JSON.
"""

from typing import Dict, List, Any, Optional
import pandas as pd
from datetime import datetime


class DataProcessor:
    """Processa dados de traceroute do RIPE Atlas."""
    
    @staticmethod
    def extract_latency(result: Dict[str, Any]) -> Optional[float]:
        """
        Extrai a latência total de um resultado de traceroute.
        
        Args:
            result: Resultado de traceroute do RIPE Atlas
            
        Returns:
            Latência em ms ou None se não disponível
        """
        if 'result' not in result:
            return None
        
        hops = result['result']
        if not hops:
            return None
        
        # Pega o último hop com RTT disponível
        for hop in reversed(hops):
            if 'result' in hop:
                for attempt in hop['result']:
                    if 'rtt' in attempt:
                        return attempt['rtt']
        
        return None
    
    @staticmethod
    def extract_hop_count(result: Dict[str, Any]) -> Optional[int]:
        """
        Extrai o número de saltos de um resultado de traceroute.
        
        Args:
            result: Resultado de traceroute do RIPE Atlas
            
        Returns:
            Número de hops ou None se não disponível
        """
        if 'result' not in result:
            return None
        
        hops = result['result']
        if not hops:
            return None
        
        # Conta hops que responderam
        hop_count = 0
        for hop in hops:
            if 'result' in hop:
                # Verifica se pelo menos uma tentativa teve resposta
                for attempt in hop['result']:
                    if 'from' in attempt or 'rtt' in attempt:
                        hop_count = hop.get('hop', 0)
                        break
        
        return hop_count if hop_count > 0 else None
    
    @staticmethod
    def check_destination_reached(
        result: Dict[str, Any],
        target_ip: str
    ) -> bool:
        """
        Verifica se o traceroute chegou ao destino.
        
        Args:
            result: Resultado de traceroute do RIPE Atlas
            target_ip: IP do destino esperado
            
        Returns:
            True se chegou ao destino, False caso contrário
        """
        if 'result' not in result or 'dst_addr' not in result:
            return False
        
        hops = result['result']
        if not hops:
            return False
        
        # Verifica o último hop
        last_hop = hops[-1]
        if 'result' in last_hop:
            for attempt in last_hop['result']:
                if 'from' in attempt:
                    # Compara com o IP de destino
                    if attempt['from'] == target_ip or attempt['from'] == result['dst_addr']:
                        return True
        
        return False
    
    @staticmethod
    def parse_traceroute_result(result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse completo de um resultado de traceroute.
        
        Args:
            result: Resultado de traceroute do RIPE Atlas
            
        Returns:
            Dicionário com métricas extraídas
        """
        return {
            'timestamp': result.get('timestamp'),
            'probe_id': result.get('prb_id'),
            'measurement_id': result.get('msm_id'),
            'af': result.get('af'),  # 4 ou 6
            'dst_addr': result.get('dst_addr'),
            'src_addr': result.get('src_addr'),
            'latency_ms': DataProcessor.extract_latency(result),
            'hop_count': DataProcessor.extract_hop_count(result),
            'destination_reached': DataProcessor.check_destination_reached(
                result,
                result.get('dst_addr', '')
            ),
            'protocol': result.get('proto', 'ICMP')
        }
    
    @staticmethod
    def results_to_dataframe(
        results: List[Dict[str, Any]],
        probe_metadata: Optional[Dict[int, Dict[str, str]]] = None
    ) -> pd.DataFrame:
        """
        Converte lista de resultados para DataFrame do pandas.
        
        Args:
            results: Lista de resultados de traceroute
            probe_metadata: Dicionário mapeando probe_id para metadados
                           (country_code, continent, etc.)
            
        Returns:
            DataFrame com os resultados processados
        """
        parsed_results = [
            DataProcessor.parse_traceroute_result(r)
            for r in results
        ]
        
        df = pd.DataFrame(parsed_results)
        
        # Converte timestamp para datetime
        if 'timestamp' in df.columns:
            df['datetime'] = pd.to_datetime(df['timestamp'], unit='s')
        
        # Adiciona metadados das probes se fornecidos
        if probe_metadata:
            df['country_code'] = df['probe_id'].map(
                lambda x: probe_metadata.get(x, {}).get('country_code', 'Unknown')
            )
            df['continent'] = df['probe_id'].map(
                lambda x: probe_metadata.get(x, {}).get('continent', 'Unknown')
            )
        
        return df
    
    @staticmethod
    def aggregate_by_time(
        df: pd.DataFrame,
        metric: str = 'latency_ms',
        freq: str = 'H'  # Hora
    ) -> pd.DataFrame:
        """
        Agrega métricas por intervalo de tempo.
        
        Args:
            df: DataFrame com resultados
            metric: Métrica a agregar ('latency_ms' ou 'hop_count')
            freq: Frequência de agregação ('H'=hora, 'D'=dia)
            
        Returns:
            DataFrame agregado
        """
        if 'datetime' not in df.columns:
            raise ValueError("DataFrame deve ter coluna 'datetime'")
        
        df_copy = df.copy()
        df_copy.set_index('datetime', inplace=True)
        
        return df_copy.groupby([
            pd.Grouper(freq=freq),
            'measurement_id',
            'af'
        ])[metric].agg(['mean', 'median', 'std', 'min', 'max']).reset_index()


# Teste básico quando executado diretamente
if __name__ == "__main__":
    # Exemplo de resultado de traceroute
    sample_result = {
        "timestamp": 1638360000,
        "prb_id": 12345,
        "msm_id": 67890,
        "af": 4,
        "dst_addr": "8.8.8.8",
        "src_addr": "192.168.1.1",
        "proto": "ICMP",
        "result": [
            {"hop": 1, "result": [{"from": "192.168.1.1", "rtt": 1.5}]},
            {"hop": 2, "result": [{"from": "10.0.0.1", "rtt": 5.2}]},
            {"hop": 3, "result": [{"from": "8.8.8.8", "rtt": 15.8}]}
        ]
    }
    
    processor = DataProcessor()
    parsed = processor.parse_traceroute_result(sample_result)
    
    print("✅ Teste de parsing:")
    print(f"   Latência: {parsed['latency_ms']} ms")
    print(f"   Hops: {parsed['hop_count']}")
    print(f"   Destino alcançado: {parsed['destination_reached']}")
