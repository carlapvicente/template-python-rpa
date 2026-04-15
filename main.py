from src.utils.logger import log
from src.robots.example_robot import ExampleRobot
import pyautogui

def main():
    log.info("=== INICIANDO EXECUÇÃO DO ROBÔ (TEMPLATE) ===")
    
    try:
        # Instancia e executa o robô de exemplo
        bot = ExampleRobot()
        bot.run()
        
        
        log.success("Execução finalizada com sucesso.")
        pyautogui.alert(text="O Robô finalizou a tarefa com sucesso!", title="Concluído")

    except KeyboardInterrupt:
        log.warning("Execução interrompida pelo usuário.")
    except RuntimeError as e:
        # Captura erros lançados pelo self.fail()
        log.error(f"O robô encerrou devido a uma falha prevista: {e}")
        pyautogui.alert(text=f"Atenção: {e}", title="Interrompido")
    except Exception as e:
        log.critical(f"Erro fatal não tratado: {e}")
        pyautogui.alert(text=f"Ocorreu um erro fatal:\n{e}", title="Erro Crítico")

if __name__ == "__main__":
    main()
