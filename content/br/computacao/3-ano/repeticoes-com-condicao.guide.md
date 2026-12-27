## Até quando?

«Bata a massa 50 vezes» é uma repetição contada. Mas a cozinheira diz: «bata **enquanto** houver bolinhas». Ninguém sabe o número antes. É preciso olhar.

Essa olhada é a **condição**. Ela é feita antes de cada volta.

!chart Início ; ?Ainda_há_bolinhas => Bata_mais_um_pouco => Pare ; Fim | Depois de bater, volte à pergunta. É isso que faz a repetição.

## Seguindo os números

Comece em 0. *Enquanto for menor que 10, some 4.*

| Número | Menor que 10? | O que fazer |
| 0 | sim | somar 4 |
| 4 | sim | somar 4 |
| 8 | sim | somar 4 |
| 12 | não | parar |

Terminou em **12**, e não em 10! A condição só é olhada entre uma soma e outra. O número pode passar do limite.

!jumps 0 +4 4 +4 8 +4 12 | Três saltos de 4. O último passa do 10.

## Quantas voltas foram?

Conte as **somas**, não os números da lista. Apareceram quatro números (0, 4, 8, 12), mas três somas. O zero já estava lá.

::: Agora com subtração
? Há 20 figurinhas. Enquanto houver mais de 5, dê 6. Com quantas você fica?
20 é mais que 5: 20 − 6 = 14.
14 é mais que 5: 14 − 6 = 8.
8 é mais que 5: 8 − 6 = 2. Pare.
= 2 figurinhas
:::

## Já começa parado

Pode acontecer de a repetição não dar **nenhuma** volta. «Enquanto estiver chovendo, espere.» Se faz sol, você não espera nada.

## E se nunca parar?

*Enquanto o número for menor que 10, some 0.* O número fica igual para sempre! É o **laço infinito**. O programa trava, dando voltas.

Para fugir dele, procure: alguma coisa dentro da repetição muda a condição?

## «Enquanto» e «até que»

São primos com o olhar trocado.

- Encha **enquanto** o balde não estiver cheio.
- Encha **até que** o balde esteja cheio.

O resultado é o mesmo.

## Experiência com moedas

Faça uma pilha de moedas. Role um dado e tire essa quantidade, *enquanto houver pelo menos 3 moedas*. Anote quantas voltas deu. Repita com a mesma pilha. O número de voltas mudou? Por que aqui não dava para dizer «repita 4 vezes»?
