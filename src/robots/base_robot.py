import pyautogui
import time
import webbrowser
import pyperclip
from src.config import settings
from src.utils.logger import log
from src.utils.html_reporter import HtmlReporter

class BaseRobot:
    def __init__(self, template_name="report_template.html"):
        log.info("Inicializando BaseRobot...")
        
        # Configurações Globais do PyAutoGUI
        pyautogui.FAILSAFE = True  # Move mouse p/ canto superior esquerdo para abortar
        pyautogui.PAUSE = settings.DELAY_PADRAO
        
        # Margem de confiança padrão para reconhecimento de imagem (0 a 1)
        self.default_confidence = 0.8
        
        # Inicializa o gerador de relatórios HTML
        self.reporter = HtmlReporter(template_name=template_name)

    def open_url(self, url):
        """Abre o navegador padrão na URL especificada"""
        log.info(f"Abrindo URL: {url}")
        webbrowser.open(url)
        # Não tem wait aqui pois o carregamento deve ser verificado visualmente com wait_for_image

    def wait(self, seconds):
        """Pausa explícita com log"""
        log.debug(f"Aguardando {seconds} segundos...")
        time.sleep(seconds)

    def wait_for_image(self, image_name, confidence=None, retries=3, wait_retry=1.0):
        """
        Aguarda a imagem aparecer na tela e retorna sua localização (Box).
        Não clica na imagem. Útil para verificar se uma página carregou.
        """
        conf = confidence or self.default_confidence
        image_file = settings.ASSETS_DIR / image_name
        
        if not image_file.exists():
            log.error(f"Arquivo de imagem não encontrado em assets: {image_name}")
            return None

        image_path = str(image_file)
        log.info(f"Aguardando imagem: {image_name} (Tentativas máx: {retries + 1})")
        
        for attempt in range(retries + 1):
            try:
                location = pyautogui.locateOnScreen(image_path, confidence=conf)
                
                if location:
                    log.success(f"Imagem '{image_name}' encontrada.")
                    return location
                else:
                    if attempt < retries:
                        log.debug(f"Tentativa {attempt + 1}/{retries + 1} falhou. Aguardando {wait_retry}s...")
                        time.sleep(wait_retry)
                    else:
                        log.warning(f"Imagem '{image_name}' não encontrada após {retries + 1} tentativas.")
                    
            except Exception as e:
                log.error(f"Erro técnico ao procurar imagem '{image_path}' (Tentativa {attempt + 1}): {repr(e)}")
                if attempt < retries:
                    time.sleep(wait_retry)
        
        return None

    def find_and_click(self, image_name, clicks=1, confidence=None, retries=3, wait_retry=1.0):
        """
        Tenta encontrar uma imagem na pasta assets e clicar nela.
        """
        location = self.wait_for_image(image_name, confidence, retries, wait_retry)
        
        if location:
            center = pyautogui.center(location)
            pyautogui.click(center, clicks=clicks)
            log.info(f"Clicado na imagem '{image_name}'.")
            return True
            
        return False

    def show_alert(self, title, message):
        """Exibe um popup nativo do sistema com uma mensagem (Pausa a execução até clicar em OK)"""
        log.info(f"Exibindo alerta visual: {title} - {message}")
        pyautogui.alert(text=message, title=title, button='OK')

    def fail(self, message):
        """Registra o motivo da falha e interrompe a execução do robô imediatamente."""
        log.error(f"FALHA DE FLUXO: {message}")
        self.reporter.add_step("Falha Crítica", "FAIL", message)
        self.reporter.save("relatorio_falha.html")
        raise RuntimeError(message)

    def type_text(self, text, interval=0.05):
        """Digita texto. Usa Ctrl+V para garantir acentuação correta."""
        log.info(f"Digitando texto: {text}")
        pyperclip.copy(str(text))
        pyautogui.hotkey('ctrl', 'v')

    def press_key(self, key, times=1):
        """Pressiona uma tecla X vezes"""
        log.debug(f"Pressionando '{key}' {times} vezes.")
        for _ in range(times):
            pyautogui.press(key)

    def extract_selection(self):
        """
        Copia o conteúdo selecionado (Ctrl+C) e retorna como texto.
        Útil para ler dados da tela após dar duplo clique em um texto.
        """
        log.debug("Extraindo seleção para o clipboard...")
        pyperclip.copy("")  # Limpa o clipboard para evitar leitura de dados antigos
        
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.3)  # Pequena pausa para o SO processar a cópia
        
        content = pyperclip.paste()
        log.info(f"Conteúdo extraído: '{content[:50]}...'")
        return content

    def select_all_and_copy(self):
        """Seleciona tudo (Ctrl+A), copia e retorna o texto."""
        pyautogui.hotkey('ctrl', 'a')
        return self.extract_selection()

    def navigate_from_anchor(self, image_name, tabs=0, clicks=1):
        """
        Aguarda uma âncora visual (ex: Label 'Nome:'), clica nela para dar foco
        e navega X vezes com TAB até o campo desejado.
        """
        # 1. Aguarda a âncora aparecer (Garante carregamento)
        location = self.wait_for_image(image_name)
        
        if location:
            # 2. Clica nela (Garante foco na janela)
            center = pyautogui.center(location)
            pyautogui.click(center, clicks=clicks)
            
            # 3. Navega até o input
            if tabs > 0:
                self.press_key('tab', times=tabs)
            return True
            
        return False

    def log_business_step(self, description, details="", screenshot=False):
        """
        Registra um passo de negócio no Log e no Relatório HTML.
        Opcionalmente tira um print da tela para o relatório.
        """
        log.info(f"[BUSINESS] {description} - {details}")
        
        screenshot_path = None
        if screenshot:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"step_{timestamp}.png"
            screenshot_path = str(settings.OUTPUT_DIR / filename)
            pyautogui.screenshot(screenshot_path)

        self.reporter.add_step(description, "PASS", details, screenshot_path)
