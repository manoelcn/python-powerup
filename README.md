# python-powerup
Esse projeto é uma ferramenta de automação desenvolvida em `python` para simplificar o processo de cadastro de produtos num sistema web. Utiliza a biblioteca `pyautogui` para simular as ações de um usuário e o `pandas` para gerir os dados vindos de uma base de dados em csv.

## Funcionalidades
- Abre o navegador e acessa o link do sistema.
- Realiza o login usando credenciais informados pela usuário.
- Lê o arquivo `produtos.csv` que contém as informações dos produtos.
- Percorre a base de dados e preenche automaticamente o formulário do sistema.

## Como executar
1. Instale as dependências do projeto:
```bash
pip install -r requirements.txt
```

2. Crie um arquivo .env na raiz do projeto e adicione as suas credenciais:
```
EMAIL=seuemail@exemplo.com
PASSWORD=suasenha
```

3. Para rodar a automação, execute o script:
```bash
python main.py
```

## Observações

1. O script utiliza coordenadas fixas para cliques (ex: x=674, y=517). Dependendo da resolução do seu monitor, poderá ser necessário ajustar esses valores.

2. O sistema web utilizado para essa automação não realiza validação real de credenciais.Então, você pode informar qualquer email e senha nos campos de login.