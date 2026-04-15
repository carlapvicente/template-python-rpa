import os
from datetime import datetime
from jinja2 import Environment, FileSystemLoader
from src.config import settings

class HtmlReporter:
    def __init__(self, template_name="report_template.html"):
        self.steps = []
        self.start_time = datetime.now()
        self.status = "EM ANDAMENTO"
        self.template_name = template_name
        
        # Configura o ambiente do Jinja2 apontando para a pasta de templates
        self.template_env = Environment(loader=FileSystemLoader(str(settings.BASE_DIR / "src" / "templates")))

    def add_step(self, description, status, details="", screenshot_path=None):
        """
        Adiciona um passo ao relatório.
        status: 'PASS', 'FAIL', 'INFO'
        """
        step = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "description": description,
            "status": status,
            "details": details,
            "screenshot": None
        }
        
        # Se tiver screenshot, ajusta o caminho para ser relativo ao HTML (para abrir em qualquer PC)
        if screenshot_path:
            filename = os.path.basename(screenshot_path)
            step["screenshot"] = filename
            
        self.steps.append(step)

    def save(self, filename="relatorio_execucao.html"):
        """Gera o arquivo HTML na pasta output"""
        end_time = datetime.now()
        duration = end_time - self.start_time
        
        # Lógica para definir cor e status final
        step_statuses = [s['status'] for s in self.steps]
        has_failure = "FAIL" in step_statuses
        status_class = "header-fail" if has_failure else "header-success"
        final_status = "FALHA" if has_failure else "SUCESSO"
        
        # Estatísticas para o gráfico
        pass_count = step_statuses.count("PASS")
        fail_count = step_statuses.count("FAIL")
        total_steps = len(step_statuses)
        pass_percent = round((pass_count / total_steps * 100), 1) if total_steps > 0 else 0
        fail_percent = round((fail_count / total_steps * 100), 1) if total_steps > 0 else 0
        
        # Carrega o template e renderiza com os dados
        template = self.template_env.get_template(self.template_name)
        html_content = template.render(
            start_time=self.start_time.strftime('%d/%m/%Y %H:%M:%S'),
            duration=str(duration).split('.')[0], # Remove milissegundos excessivos
            status_class=status_class,
            final_status=final_status,
            steps=self.steps,
            stats={
                "pass": pass_count,
                "fail": fail_count,
                "total": total_steps,
                "pass_pct": pass_percent,
                "fail_pct": fail_percent,
                "pass_bar_style": f'style="width: {pass_percent}%"',
                "fail_bar_style": f'style="width: {fail_percent}%"'
            }
        )
        
        output_path = settings.OUTPUT_DIR / filename
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)
            
        return str(output_path)