# Setup com Conda - Guia Rápido

## Ambiente Conda Criado ✅

Ambiente: `redes`
Python: 3.11.14

## Comandos para Usar

### 1. Ativar o Ambiente

**SEMPRE** execute este comando antes de trabalhar no projeto:

```bash
conda activate redes
```

### 2. Instalar Dependências

```bash
# Certifique-se de estar no diretório do projeto
cd /home/cerf/development/college/redes_t2

# Instale as dependências
pip install -r requirements.txt
```

### 3. Verificar Instalação

```bash
python --version  # Deve mostrar Python 3.11.x
python -c "import ripe.atlas.cousteau; print('OK')"
```

### 4. Desativar o Ambiente (quando terminar)

```bash
conda deactivate
```

## Setup Automático (Recomendado)

Execute o script de setup que faz tudo automaticamente:

```bash
# Tornar executável (só precisa fazer uma vez)
chmod +x scripts/setup_conda.sh

# Executar setup
source scripts/setup_conda.sh
```

**IMPORTANTE**: Use `source` em vez de `./` para que o ambiente seja ativado na sua sessão atual.

## Workflow Completo

```bash
# 1. Ativar ambiente
conda activate redes

# 2. Configurar API key
nano config.yaml  # Adicione sua API key

# 3. Descobrir IPs dos serviços
./scripts/discover_ips.sh

# 4. Atualizar IPs em config.yaml
nano config.yaml

# 5. Selecionar probes
python src/measurements/select_probes.py

# 6. TESTE PILOTO (⚠️ NÃO PULE!)
python src/measurements/test_pilot.py

# 7. Aguardar 2-5 minutos, então validar
python src/measurements/fetch_test_results.py

# 8. Se OK, iniciar medições de 24h
python src/measurements/start_measurements.py

# 9. Quando terminar de trabalhar
conda deactivate
```

## Troubleshooting

### Erro: "conda: command not found"
Certifique-se de que o conda está instalado e no PATH.

### Erro ao instalar dependências
```bash
# Tente atualizar o pip primeiro
conda activate redes
pip install --upgrade pip
pip install -r requirements.txt
```

### Ambiente não ativa
```bash
# Inicialize o conda shell
conda init bash
# Feche e abra o terminal novamente
conda activate redes
```

## Verificar Ambiente Ativo

Quando o ambiente está ativo, você verá `(redes)` no início do prompt:

```
(redes) user@host:~/path$
```
