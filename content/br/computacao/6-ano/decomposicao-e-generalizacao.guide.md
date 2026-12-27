## A festa junina inteira de uma vez?

«Organizem a festa junina.» Dito assim, assusta. Agora veja:

!tree Festa(Comida(milho,caldo),Dança(quadrilha,som),Bandeirinhas) | Um problema que assusta vira tarefas que cabem em uma tarde.

Isso é **decompor**. Cada folha da árvore pode ser entregue a um grupo.

## Cortou demais ou de menos?

- De menos: «cuidar da comida». Ainda ninguém sabe o que fazer.
- Demais: «pegar a faca com a mão direita». Não ajuda.
- No ponto: «cozinhar 40 espigas até as 16h». Tem fim e dá para conferir.

## O olho que procura o igual

A turma precisa calcular três coisas:

> pintura do muro: 6 × 2 /
> piso do palco: 5 × 4 /
> toalha da mesa: 3 × 1

O que se repete? A multiplicação. O que muda? Os dois números. **Generalizar** é escrever uma vez só a parte igual e deixar buracos nas partes que mudam.

```py
def area(base, altura):
    return base * altura

print(area(6, 2))
print(area(5, 4))
print(area(3, 1))
---
12
20
3
```

Os buracos chamam-se **parâmetros**. Os valores que os preenchem, aqui 6 e 2, são os **argumentos**.

## A ordem dos argumentos

Em area(6, 2) tanto faz. Mas em uma função que divide, não!

```py
def cada_um(balas, criancas):
    return balas // criancas

print(cada_um(30, 6))
print(cada_um(6, 30))
---
5
0
```

O programa rodou nos dois casos. Só um fez sentido.

::: Procure o padrão
? Escadinhas de cubos: 1 degrau usa 1 cubo, 2 usam 3, 3 usam 6. Quantos usam 5 degraus?
Cada degrau novo acrescenta o seu número.
4 degraus: 6 + 4 = 10.
5 degraus: 10 + 5 = 15.
= 15 cubos
:::

## Generalizar com cuidado

«Todos os pássaros que vi voam, logo todo pássaro voa.» A ema discorda. Uma regra tirada de poucos exemplos precisa ser **testada** em casos diferentes, inclusive nos esquisitos: zero, um, números enormes.

## Funções que ajudam funções

Quanto custa a tinta do muro? Primeiro a área, depois as latas, depois o preço. Três funções pequenas, cada uma usando a anterior. Se o preço da lata mudar, você mexe em um lugar só.

## Missão: receita para qualquer número

Pegue uma receita da família para quatro pessoas. Escreva a versão geral, com a quantidade para **n** pessoas. Teste com 4: deu a receita original? Teste com 10. Algum ingrediente ficou estranho, como 2,5 ovos? Que regra você criaria para esse caso?
