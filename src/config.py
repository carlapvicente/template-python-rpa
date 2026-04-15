import os
from dotenv import load_dotenv
from pathlib import Path

# Carrega variáveis do arquivo .env
load_dotenv()

class Config:
    # Caminhos Absolutos (Ajuda a evitar erros de "arquivo não encontrado")
    BASE_DIR = Path(__file__).parent.parent
    ASSETS_DIR = BASE_DIR / "assets"
    OUTPUT_DIR = BASE_DIR / "output"

    # Configurações de Execução
    DELAY_PADRAO = float(os.getenv("EXECUTION_DELAY", 0.5))
    
    # Credenciais (Exemplo)
    USER = os.getenv("USER")
    PASSWORD = os.getenv("PASSWORD")

    @staticmethod
    def ensure_dirs():
        """Garante que as pastas de saída existam"""
        Config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        Config.ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Instância global
settings = Config()
settings.ensure_dirs()
