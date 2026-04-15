from src.robots.base_robot import BaseRobot
from src.utils.logger import log
import pyautogui
import re

class ExampleRobot(BaseRobot):
    def __init__(self):
        # Aqui você define qual template quer usar para ESTE robô específico
        # Se deixar vazio, usa o padrão. Se colocar o seu customizado, usa ele.
        super().__init__(template_name="custom_theme.html")

    def run(self):
        """Fluxo principal do robô de exemplo"""
        self.log_business_step("Início", "Iniciando fluxo de pesquisa Google")
        
        # 1. Abrir o site
        self.open_url("https://www.google.com")
        
        # 2. Verificar se carregou (Exemplo didático: aqui você usaria um print do logo do Google)
        # Como é um template genérico, vamos usar um wait simples, 
        # mas em produção você usaria: self.wait_for_image("logo_google.png")
        self.wait(3)
        self.log_business_step("Acesso ao Site", "Google aberto com sucesso")
        
        # 3. Pesquisa
        self.type_text("Cotação Dólar")
        pyautogui.press("enter")
        self.wait(2)
        
        # 4. Captura Rápida (Exemplo: Selecionar tudo e pegar o texto)
        texto_pagina = self.select_all_and_copy()

        # REGEX: Procura por números (com vírgula) que vêm antes de "Real brasileiro"
        # Padrão: (\d+,\d+) seguido de espaços e "Real brasileiro"
        match = re.search(r"(\d+,\d+)\s+Real brasileiro", texto_pagina)

        if match:
            valor_encontrado = match.group(1)
            self.log_business_step("Extração de Dados", f"Valor encontrado: {valor_encontrado}", screenshot=False)
        else:
            log.warning("Não foi possível encontrar o padrão de valor no texto da página.")
            self.reporter.add_step("Extração de Dados", "FAIL", "Regex não encontrou valor")

        # Exemplo de captura de evidência (screenshot)
        # Em um cenário real, você validaria se apareceu o gráfico do dólar
        screenshot_path = "output/evidencia_pesquisa.png"
        pyautogui.screenshot(screenshot_path)
        log.success(f"Pesquisa realizada e evidência salva em: {screenshot_path}")
        
        # Adiciona passo final com a evidência no relatório
        self.reporter.add_step("Fim da Execução", "PASS", "Pesquisa concluída", screenshot_path)
        self.reporter.save("relatorio_final.html")