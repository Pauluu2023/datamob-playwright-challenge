# language: pt

Funcionalidade: Autenticação de Usuários na Aplicação
  Como um usuário cadastrado no SauceDemo
  Quero realizar login com minhas credenciais
  Para acessar o catálogo de produtos ou visualizar mensagens de bloqueio

  Cenário: Login efetuado com sucesso (Fluxo Positivo)
    Dado que o usuário está na página inicial de login
    Quando insere o usuário "standard_user" e a senha "secret_sauce"
    Então deve ser redirecionado para a página de catálogo de produtos

  Cenário: Tentativa de login com usuário bloqueado (Fluxo Negativo)
    Dado que o usuário está na página inicial de login
    Quando insere o usuário "locked_out_user" e a senha "secret_sauce"
    Então deve visualizar a mensagem de erro "Epic sadface: Sorry, this user has been locked out."