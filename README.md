# 🤖 Template Python RPA

Este é um template profissional e modular para o desenvolvimento de robôs de automação (RPA) utilizando **Python**, focado em boas práticas de Engenharia de Software.

O projeto utiliza o gerenciador de pacotes **uv** para alta performance e **PyAutoGUI** para interações visuais, além de um sistema robusto de relatórios em HTML customizáveis.

## 🚀 Tecnologias Utilizadas

*   **[uv](https://github.com/astral-sh/uv):** Gerenciamento de dependências e ambientes virtuais ultra-rápido.
*   **Python 3.12+**: Linguagem base.
*   **PyAutoGUI:** Automação de mouse e teclado.
*   **OpenCV:** Reconhecimento de imagem avançado (usado pelo PyAutoGUI).
*   **Loguru:** Sistema de logs moderno e limpo.
*   **Jinja2:** Motor de templates para geração de relatórios HTML.
*   **Python-dotenv:** Gerenciamento seguro de variáveis de ambiente.

## 📂 Estrutura do Projeto

```text
template-python-rpa/
├── assets/               # Imagens para reconhecimento visual (âncoras, botões)
├── output/               # Logs de execução, prints de evidência e relatórios HTML
├── src/
│   ├── config.py         # Configurações globais e leitura do .env
│   ├── robots/           # Onde ficam os scripts dos robôs
│   │   ├── base_robot.py # Classe Mãe com métodos reutilizáveis (clique seguro, wait, report)
│   │   └── example_robot.py # Exemplo de implementação
│   ├── templates/        # Arquivos HTML (Jinja2) para o relatório
│   └── utils/            # Ferramentas auxiliares (logger, reporter)
├── .env                  # Variáveis de ambiente (senhas, logins) - NÃO COMITAR
├── main.py               # Ponto de entrada (Orquestrador)
├── pyproject.toml        # Dependências do projeto
└── README.md             # Documentação
```

## ⚙️ Configuração e Instalação

1.  **Instale o UV:**
    Caso ainda não tenha o `uv` instalado:
    ```bash
    # Windows (PowerShell)
    powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
    
    # Linux/Mac
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

2.  **Clone o repositório e instale as dependências:**
    ```bash
    git clone <url-do-repositorio>
    cd template-python-rpa
    uv sync
    ```

3.  **Configure o ambiente:**
    Crie um arquivo `.env` na raiz do projeto (baseado nas chaves usadas em `src/config.py`):
    ```env
    HEADLESS_MODE=False
    EXECUTION_DELAY=0.5
    USER=seu_usuario
    PASSWORD=sua_senha
    ```

## ▶️ Como Executar

Para rodar o robô de exemplo (que pesquisa no Google):

```bash
uv run main.py
```

Isso irá:
1.  Abrir o navegador.
2.  Pesquisar a cotação do dólar.
3.  Extrair o valor usando Regex.
4.  Gerar um relatório HTML na pasta `output/`.

## 🛠️ Criando um Novo Robô

Para criar seu próprio robô, crie um arquivo em `src/robots/` (ex: `meu_robo.py`) e herde de `BaseRobot`:

```python
from src.robots.base_robot import BaseRobot
from src.utils.logger import log

class MeuRobo(BaseRobot):
    def __init__(self):
        # Escolha o template do relatório (padrão ou customizado)
        super().__init__(template_name="custom_theme.html")

    def run(self):
        self.log_business_step("Início", "Iniciando processo")
        
        # Abrir URL
        self.open_url("https://sistema.empresa.com")
        
        # Esperar carregamento visual
        if self.wait_for_image("logo_sistema.png"):
            # Digitar e navegar
            self.type_text("usuario")
            self.press_key("tab")
        else:
            self.fail("Sistema não carregou!")
```

Depois, ajuste o `main.py` para chamar o seu novo robô.

## 📊 Funcionalidades Principais

*   **Navegação Segura:** Métodos como `wait_for_image` possuem retry automático (tentam várias vezes antes de falhar).
*   **Relatórios Automáticos:** Cada execução gera um HTML com status (Pass/Fail), duração e prints de tela dos passos importantes.
*   **Clipboard & Regex:** Métodos `select_all_and_copy` e `extract_selection` para ler dados da tela de forma rápida e confiável, sem depender de OCR lento.
*   **Temas:** Suporte a múltiplos temas de relatório (ex: `custom_theme.html` com estilo Dark/Neon).

---
Desenvolvido para fins de estudo e padronização de RPA com Python.