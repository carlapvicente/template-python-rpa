from loguru import logger
import sys
from src.config import settings

def setup_logger():
    # Remove o logger padrão para configurarmos do zero
    logger.remove()

    # 1. Saída no Console (Colorida e Simples)
    logger.add(
        sys.stderr,
        format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
        level="INFO"
    )

    # 2. Saída em Arquivo (Detalhada para Debug)
    log_file = settings.OUTPUT_DIR / "execution.log"
    logger.add(
        log_file,
        rotation="10 MB", # Cria novo arquivo quando chegar a 10MB
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{function}:{line} - {message}",
        level="DEBUG"
    )

    return logger

# Expõe o objeto 'log' para ser importado nos outros arquivos
log = setup_logger()
