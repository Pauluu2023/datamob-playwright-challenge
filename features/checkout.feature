# language: pt

Funcionalidade: Gestão do Carrinho de Compras
  Como um comprador autenticado
  Quero adicionar produtos ao carrinho
  Para seguir para a etapa de pagamento

  Cenário: Adicionar produto ao carrinho com sucesso
    Dado que o usuário está autenticado na plataforma com "standard_user" e "secret_sauce"
    Quando adiciona a mochila "Sauce Labs Backpack" ao carrinho
    Então o contador do ícone do carrinho deve indicar "1" item