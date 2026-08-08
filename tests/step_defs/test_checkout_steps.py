from pytest_bdd import scenarios, given, when, then, parsers
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import Config

scenarios('../../features/checkout.feature')

@given(parsers.parse('que o usuário está autenticado na plataforma com "{username}" e "{password}"'))
def user_authenticated(login_page: LoginPage, inventory_page: InventoryPage, username, password):
    login_page.navigate_to(Config.BASE_URL)
    login_page.perform_login(username, password)
    inventory_page.validate_on_inventory_page()

@when(parsers.parse('adiciona a mochila "{product_name}" ao carrinho'))
def add_product(inventory_page: InventoryPage, product_name):
    # Executa a ação de adicionar o produto mapeado
    inventory_page.add_backpack_to_cart()

@then(parsers.parse('o contador do ícone do carrinho deve indicar "{expected_count}" item'))
def verify_cart_count(inventory_page: InventoryPage, expected_count):
    inventory_page.validate_cart_badge_count(expected_count)