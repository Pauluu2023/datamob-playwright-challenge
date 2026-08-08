import sys
import os

# Adiciona a raiz do projeto ao sys.path do Python
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


import base64
import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# 1. Fixture que cria a página e a anexa ao item de teste do Pytest
@pytest.fixture
def page(context, request):
    page: Page = context.new_page()
    # Atribui a referência da página ao nó do teste ativo
    request.node._page = page
    yield page
    page.close()

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)

@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)

# 2. Hook do Pytest-HTML para injetar o screenshot no relatório após a execução
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Executa a captura na fase de execução (call) dos passos
    if report.when == "call":
        # Recupera a página armazenada no nó do teste
        page: Page = getattr(item, "_page", None)
        
        if page:
            try:
                screenshot_bytes = page.screenshot(full_page=True)
                screenshot_base64 = base64.b64encode(screenshot_bytes).decode('utf-8')
                
                pytest_html = item.config.pluginmanager.getplugin("html")
                if pytest_html:
                    extra = getattr(report, "extra", [])
                    html_img = f'<div><p><b>Evidência do Estado Final:</b></p><img src="data:image/png;base64,{screenshot_base64}" alt="screenshot" style="width:600px;height:auto;border:1px solid #ccc;" onclick="window.open(this.src)"/></div>'
                    extra.append(pytest_html.extras.html(html_img))
                    report.extra = extra
            except Exception as e:
                print(f"Erro ao capturar screenshot: {e}")