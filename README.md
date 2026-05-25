# Jogo da Forca em Python

Projeto simples de terminal para praticar Python com:

- variáveis
- listas
- `if` e `else`
- `while`
- funções
- `input()`

O jogo escolhe uma palavra aleatória, mostra todos os estados da forca conforme os erros e deixa o jogador tentar descobrir a palavra letra por letra.

## Como executar

Você só precisa ter Python 3 instalado.

```bash
python jogo_da_forca.py
```

No Windows, se `python` não funcionar, tente:

```bash
py jogo_da_forca.py
```

## O que tem neste projeto

- `jogo_da_forca.py`: código principal do jogo
- `requirements.txt`: este projeto não usa bibliotecas externas
- `.gitignore`: arquivos que não precisam ir para o GitHub

## Como o jogo funciona

1. O programa escolhe uma palavra aleatória.
2. O jogador digita uma letra por rodada.
3. Se a letra estiver na palavra, ela aparece.
4. Se a letra estiver errada, a forca avança.
5. O jogo termina quando a palavra é completada ou quando as tentativas chegam a zero.

## Ideias para melhorar

- adicionar mais palavras
- criar níveis de dificuldade
- separar palavras por temas
- adicionar pontuação
- permitir jogar novamente sem fechar o programa
