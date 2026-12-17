# Gerador de senhas seguras

Gerador de senhas seguras via terminal, desenvolvido em Python com os módulos
`secrets` e `string`.

## Funcionalidades

- Gera senhas aleatórias no terminal.
- [Tamanho da senha: escolhido pelo usuário / fixo em X caracteres]
- [Tipos de caracteres usados: letras maiúsculas, minúsculas, números e símbolos]

## Por que `secrets` e não `random`?

O módulo `random` serve para sorteios comuns, mas seus valores podem ser
previstos. O `secrets` foi feito para segurança: usa a fonte de aleatoriedade
do sistema operacional e gera valores imprevisíveis, adequados para senhas.

## Como rodar

Requisito: Python 3 (não precisa instalar nenhuma biblioteca extra).

    python gerador_de_senhas1.py

## Melhorias futuras

- Escolher o tamanho e os tipos de caracteres pelo usuário
- Garantir ao menos um caractere de cada tipo escolhido
- Evitar caracteres parecidos (como `O` e `0`, `l` e `1`)
- Copiar a senha para a área de transferência
- Testes automatizados
