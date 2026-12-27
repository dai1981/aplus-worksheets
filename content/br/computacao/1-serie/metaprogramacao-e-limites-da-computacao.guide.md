## Código é texto, texto é dado

O que há dentro de um arquivo .py? Letras. O interpretador é um programa que lê essas letras e age. Para ele, o **seu** programa é apenas a entrada. Um corretor que sublinha erros, um compilador, um ofuscador: todos são programas que tratam programas.

```py
codigo = "x = 6\nprint(x * 7)"
print(codigo.count("x"))
exec(codigo)
---
2
42
```

Na segunda linha, o código foi tratado como texto. Na terceira, como ordem. (Nunca use exec com texto vindo de desconhecidos: seria obedecer a qualquer um.)

## Funções que recebem funções

Se função é um valor, pode ser argumento.

```py
def duas_vezes(f, x):
    return f(f(x))

print(duas_vezes(lambda n: n + 3, 10))
print(duas_vezes(lambda s: s + "!", "oi"))
---
16
oi!!
```

A função *duas_vezes* não sabe o que f faz. É pura abstração do «aplicar de novo».

| Ferramenta | Entra | Sai |
| map | lista de n itens | lista de n itens |
| filter | lista de n itens | n ou menos |
| reduce | lista de n itens | um valor |

A coluna da direita desfaz a confusão entre as duas primeiras.

```py
precos = [12, 45, 8, 30]
caros = list(filter(lambda p: p > 10, precos))
print(list(map(lambda p: p * 2, caros)))
---
[24, 90, 60]
```

## A pergunta de Turing

Em 1936, antes de existirem computadores como os nossos, Alan Turing perguntou: haverá um programa que examine **qualquer** programa e diga, sem errar, se ele vai terminar ou rodar para sempre?

A resposta é não. E a prova cabe em um parágrafo.

::: A prova pelo teimoso
? Suponha que exista termina(p), que sempre acerta. Construa o programa teimoso: «se termina(teimoso), entre em laço infinito; senão, pare». O teimoso termina?
Se termina diz sim, ele roda para sempre: errou.
Se termina diz não, ele para: errou.
= contradição: termina não pode existir
:::

Não é falta de máquina potente. É impossibilidade **lógica**, como achar o maior número inteiro.

## Dois tipos de «não dá»

- **Indecidível:** nenhum algoritmo resolve todos os casos. Exemplo: o problema da parada.
- **Inviável:** há algoritmo, mas demoraria demais. Testar todos os trajetos entre 25 cidades daria um número de combinações que nenhuma máquina percorre em tempo útil.

No segundo caso, aceitamos soluções **boas**, não ótimas. O aplicativo de entregas faz isso o dia todo.

## E na prática?

Seu editor avisa «este laço pode não terminar». Como, se é impossível? Porque ele não promete acertar sempre. Reconhece alguns casos e se cala nos outros. Um limite teórico não proíbe ferramentas úteis; proíbe promessas **universais**. Desconfie de quem vende um antivírus que detecta tudo: também isso é indecidível.

## Escreva um programa que escreve

Faça um programa que receba uma lista de perguntas e gere o **código** de um quiz em Python, salvo em um arquivo. Execute o arquivo gerado. Depois debatam: se o gerador tiver um erro, quantos quizzes nascem errados? O que isso ensina sobre as ferramentas de IA que escrevem código?
