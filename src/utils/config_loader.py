"""
Utilitário para carregar e validar configurações do projeto.
"""

import yaml
from pathlib import Path
from typing import Dict, Any


class ConfigLoader:
    """Carrega e valida configurações do arquivo config.yaml"""
    
    def __init__(self, config_path: str = "config.yaml"):
        """
        Inicializa o carregador de configurações.
        
        Args:
            config_path: Caminho para o arquivo de configuração
        """
        self.config_path = Path(config_path)
        self.config = self._load_config()
        self._validate_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Carrega o arquivo YAML de configuração."""
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Arquivo de configuração não encontrado: {self.config_path}\n"
                f"Copie config.yaml.example para config.yaml e configure sua API key."
            )
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def _validate_config(self):
        """Valida a estrutura e valores do arquivo de configuração."""
        # Validar API key
        api_key = self.config.get('ripe_atlas', {}).get('api_key')
        if not api_key or api_key == "YOUR_API_KEY_HERE":
            raise ValueError(
                "API key do RIPE Atlas não configurada!\n"
                "Edite config.yaml e adicione sua API key."
            )
        
        # Validar targets
        targets = self.config.get('measurements', {}).get('targets', [])
        if len(targets) < 3:
            raise ValueError("É necessário configurar pelo menos 3 destinos.")
        
        # Validar seleção de probes
        probes = self.config.get('probes', {})
        if probes.get('total') != 45:
            raise ValueError("Total de probes deve ser 45.")
        
        selection = probes.get('selection', {})
        if len(selection) != 5:
            raise ValueError("Devem ser selecionados 5 continentes.")
        
        for continent, countries in selection.items():
            if len(countries) != 3:
                raise ValueError(
                    f"Continente {continent} deve ter 3 países, "
                    f"mas tem {len(countries)}."
                )
    
    def get(self, *keys, default=None):
        """
        Obtém valor da configuração usando chaves aninhadas.
        
        Args:
            *keys: Chaves para navegar na estrutura (ex: 'ripe_atlas', 'api_key')
            default: Valor padrão se a chave não existir
            
        Returns:
            Valor da configuração ou default
        """
        value = self.config
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            else:
                return default
            if value is None:
                return default
        return value
    
    @property
    def api_key(self) -> str:
        """Retorna a API key do RIPE Atlas."""
        return self.get('ripe_atlas', 'api_key')
    
    @property
    def targets(self) -> list:
        """Retorna a lista de destinos para medição."""
        return self.get('measurements', 'targets', default=[])
    
    @property
    def probe_selection(self) -> dict:
        """Retorna a seleção de probes por continente e país."""
        return self.get('probes', 'selection', default={})
    
    @property
    def measurement_duration(self) -> int:
        """Retorna a duração das medições em segundos."""
        return self.get('measurements', 'duration', default=86400)
    
    @property
    def measurement_interval(self) -> int:
        """Retorna o intervalo entre medições em segundos."""
        return self.get('measurements', 'interval', default=3600)


# Teste básico quando executado diretamente
if __name__ == "__main__":
    try:
        config = ConfigLoader()
        print("✅ Configuração carregada com sucesso!")
        print(f"   API Key: {config.api_key[:10]}...")
        print(f"   Destinos: {len(config.targets)}")
        print(f"   Continentes: {len(config.probe_selection)}")
    except Exception as e:
        print(f"❌ Erro ao carregar configuração: {e}")
