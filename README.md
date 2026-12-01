# 🧮 Minha primeira calculadora em Python

Esse é o meu primeiro projeto de programação! 🎉

É uma calculadora que roda no terminal, com um menu que se repete até eu escolher sair. Fiz para treinar `while`, `if`, `elif` e `else`.

## O que ela faz

- Soma, subtração, multiplicação e divisão
- Mostra o menu de novo depois de cada conta
- Não deixa dividir por zero
- Avisa quando a opção digitada não existe

## O que eu treinei

- `while` para repetir o menu
- `if`, `elif` e `else` para escolher a operação
- `input()` com `int()` e `float()`
- f-strings para mostrar os resultados

## Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/)
2. Baixe o arquivo `calculadoraprojeto1.py`
3. Abra o terminal na pasta do arquivo e digite:

```bash
python calculadoraprojeto1.py
```

## Exemplo

```
=====Escolha uma forma de calculo=====
1 - Soma
2 - Subtração
3 - Divisão
4 - Multiplicação
5 - Encerrar
=======================================
Escolha qual conta deseja fazer: 1
Escolha um número: 10
Escolha outro número: 5
A soma entre 10.0 e 5.0 é: 15.0
```

## O que aprendi com os erros 🐛

No começo meu programa pedia os números até quando eu escolhia sair, e a mensagem de opção inválida nunca aparecia. Descobri que era culpa da **indentação**: em Python, o recuo do código decide a qual `if` cada `else` pertence. Foi um bom aprendizado!

## O que vem depois

- [ ] Não deixar o programa quebrar se eu digitar uma letra (`try/except`)
- [ ] Separar as contas em funções
- [ ] Adicionar potência e raiz quadrada

---

Feito por **Hygino**, aprendendo um projeto de cada vez 🚀
