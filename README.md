
# 📞 Automação de Filas de Atendimento

Documentação interna da automação desenvolvida para agilizar a troca de filas de atendimento (transferindo da fila de Suporte para o Comercial ou Financeiro e vice-versa) no sistema de ramais (URA) da empresa. 

Este projeto foi desenhado para rodar de forma autônoma na infraestrutura local, realizando o login no painel de administração web, navegando até os menus de configuração (IVR > Key Pressing Events) e aplicando as alterações sem necessidade de intervenção manual.

## 🚀 Tecnologias Utilizadas

* **Python 3.12+**: Linguagem base do projeto.
* **uv**: Gerenciador de dependências e ambientes virtuais.
* **Playwright**: Responsável pela navegação e interação com o painel do URA. O script está configurado para utilizar a instalação nativa do Google Chrome das máquinas da empresa (`channel="chrome"`), executando o processo em segundo plano de forma invisível ao usuário (`headless=True`).
* **PyInstaller**: Utilizado para empacotar o código e suas dependências em um único arquivo executável (`.exe`), eliminando a necessidade de instalar o Python nos computadores que rodarão a rotina.
* **python-dotenv**: Para o carregamento e leitura segura das variáveis de ambiente (credenciais).

## ⚙️ Arquitetura e Funcionamento

O fluxo de execução do bot foi projetado da seguinte forma:

1. **Leitura de Credenciais**: Para manter a segurança das senhas do painel, os dados de acesso não ficam no código. Ao iniciar, o executável busca as credenciais no diretório do usuário local, exigindo que exista um arquivo de ambiente em `~/Desktop/credenciais/.env`.
   *(O arquivo deve possuir as chaves: `PAINEL_URL`, `PAINEL_USUARIO` e `PAINEL_SENHA`)*.
2. **Automação de Interface**: O robô abre uma instância silenciosa do Google Chrome, insere as credenciais lidas no `.env` e acessa o sistema.
3. **Modificação das Filas**: O script navega pela estrutura de menus (`Call Features > IVR > Edit > Key Pressing Events`), identifica os eventos configurados para a `FILA_SUPORTE` e altera os direcionamentos para a `FILA_COMERCIAL` e `FILA_FINANCEIRO`.
4. **Validação**: Por fim, clica em *Save* e aguarda o botão *Apply Changes* ficar visível para aplicar as mudanças definitivamente na URA, encerrando a conexão logo em seguida.

## ⏰ Deploy (Rotina no Windows)

A execução recorrente do robô ocorre através da integração do executável compilado com o **Agendador de Tarefas do Windows** (Task Scheduler) na máquina destinada à operação:

* Uma **Tarefa Básica** é criada para o processo (ex: `Mudar Fila de Atendimento`).
* O **Disparador** é configurado de acordo com a regra de negócio e horários de entrada/saída das equipes.
* A **Ação** aciona diretamente o executável `.exe` gerado previamente.
