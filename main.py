import os
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

diretorio_credenciais = os.path.join(os.path.expanduser("~"), "Desktop", "credenciais")
load_dotenv(os.path.join(diretorio_credenciais, ".env"))

URL = os.getenv("PAINEL_URL")
USUARIO = os.getenv("PAINEL_USUARIO")
SENHA = os.getenv("PAINEL_SENHA")

if not URL or not USUARIO or not SENHA:
    raise Exception("Erro ao iniciar automação!")

with sync_playwright() as p:

    browser = p.chromium.launch(headless=True, channel="chrome")

    page = browser.new_page()

    page.goto(URL)

    page.get_by_role("textbox", name="Please enter the username").fill(USUARIO)
    page.get_by_role("textbox", name="Please enter the password").fill(SENHA)
    page.get_by_role("button", name="Login").click()

    page.get_by_text("Call Features").click()
    page.get_by_role("menuitem", name="IVR").click()
    page.get_by_title("Edit").first.click()
    page.get_by_role("tab", name="Key Pressing Events").click()

    page.get_by_text("FILA_SUPORTE").first.click()
    page.get_by_role("menuitem", name="FILA_COMERCIAL").click()

    page.get_by_text("FILA_SUPORTE").nth(2).click()
    page.get_by_role("menuitem", name="FILA_FINANCEIRO").click()

    page.get_by_role("button", name="Save").click()

    botao_aplicar = page.get_by_role("button", name="Apply Changes")
    botao_aplicar.wait_for(state="visible")
    botao_aplicar.click()

    browser.close()
