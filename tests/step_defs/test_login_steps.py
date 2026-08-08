from pytest_bdd import scenarios, given, when, then, parsers
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import Config

# Liga o arquivo de feature aos métodos de teste
scenarios('../../features/login.feature')

@given('que o usuário está na página inicial de login')
def navigate_to_login(login_page: LoginPage):
    login_page.navigate_to(Config.BASE_URL)

@when(parsers.parse('insere o usuário "{username}" e a senha "{password}"'))
def fill_credentials(login_page: LoginPage, username, password):
    login_page.perform_login(username, password)

@then('deve ser redirecionado para a página de catálogo de produtos')
def verify_inventory(inventory_page: InventoryPage):
    inventory_page.validate_on_inventory_page()

@then(parsers.parse('deve visualizar a mensagem de erro "{error_message}"'))
def verify_error_message(login_page: LoginPage, error_message):
    login_page.validate_error_message(error_message)