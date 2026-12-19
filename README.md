<div align="center">

# Python Bug Fixing · Exercícios de depuração

**Seis funções em Python com bugs reais e comuns, uma suíte de testes para encontrá-los e soluções comentadas explicando cada correção.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Soluções](https://img.shields.io/badge/solu%C3%A7%C3%B5es-22%2F22%20testes-2EA043?style=flat-square)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue?style=flat-square)](LICENSE)

🇧🇷 Português · [🇺🇸 English](README.en.md)

</div>

## O problema

Depurar é uma das habilidades mais usadas no dia a dia e uma das menos treinadas. Tutoriais ensinam a escrever
código novo; quase nenhum ensina a olhar um código que *parece* certo, roda sem erro de sintaxe e mesmo assim dá o
resultado errado, trava ou estoura a pilha. Os bugs que mais aparecem em código Python de verdade (off-by-one,
argumento padrão mutável, caso base faltando, laço infinito) são justamente os que passam despercebidos numa leitura
rápida.

## A solução

Um repositório de exercícios autocontidos, sem dependências além do `pytest`:

- **`buggy/`:** seis funções com a especificação certa na docstring e um bug real na implementação. Cada arquivo roda sozinho e mostra o bug acontecendo.
- **`tests/`:** uma suíte com 22 testes que denuncia os bugs. Funções que entram em laço infinito **não travam a suíte**: cada chamada suspeita roda com limite de tempo e o teste falha com a mensagem "provável laço infinito".
- **`solutions/`:** as versões corrigidas, cada uma com um comentário explicando exatamente o que estava errado e por que a correção funciona.

| # | Arquivo | Categoria do bug |
|---|------|---------------|
| 1 | `ex1_sum_range.py` | Off-by-one (`range()` exclui o fim) |
| 2 | `ex2_add_item.py` | Argumento padrão mutável |
| 3 | `ex3_is_valid_price.py` | Caminho sem `return` / `==` em vez de `is` para `None` |
| 4 | `ex4_factorial.py` | Caso base da recursão errado ou ausente |
| 5 | `ex5_word_count.py` | `KeyError` no dicionário + entrada sem normalização |
| 6 | `ex6_binary_search.py` | Laço infinito por atualização errada dos limites |

## Tecnologias

Python 3 (só biblioteca padrão nos exercícios) e pytest. O limite de tempo dos testes usa `threading`, então
funciona igual no Windows, no macOS e no Linux, sem plugins.

## Resultado

- **Soluções verificadas:** `EXERCISES=solutions pytest` passa nos **22 testes**.
- **Exercícios que de fato exercitam:** contra `buggy/`, a suíte termina em poucos segundos com **10 falhas e 12 acertos**, incluindo os casos de laço infinito, que antes travavam a execução para sempre.
- **Seis padrões de bug** que aparecem o tempo todo em código real, para reconhecer de bate-pronto.

## Como usar

```bash
pip install -r requirements.txt

pytest tests/ -v                       # roda contra buggy/ (espere falhas)
```

1. Abra cada arquivo em `buggy/`, leia a docstring (ela diz o comportamento esperado e dá exemplos) e corrija o bug ali mesmo, sem mudar a assinatura da função.
2. Rode `pytest tests/ -v` de novo até tudo passar.
3. Compare sua correção com `solutions/`.

Para conferir as soluções de referência:

```bash
EXERCISES=solutions pytest tests/ -v            # macOS/Linux
$env:EXERCISES="solutions"; pytest tests/ -v    # Windows PowerShell
```

Cada arquivo de `buggy/` também roda sozinho (`python buggy/ex4_factorial.py`) para ver o bug acontecer: resultado
errado, exceção ou travamento. `ex4` e `ex6` podem estourar a recursão ou travar com certas entradas; esse é o bug,
não um erro do exercício.

## Estrutura

```
buggy/                 implementações com bug (comece por aqui)
solutions/             versões corrigidas + explicação de cada correção
tests/test_exercises.py  suíte pytest (EXERCISES=buggy|solutions)
requirements.txt       pytest
```

## Licença

[MIT](LICENSE).

---

<div align="center">

Feito por **Roberto Belchior** · [Bit & Traço](https://any.bittracos.workers.dev)

</div>
