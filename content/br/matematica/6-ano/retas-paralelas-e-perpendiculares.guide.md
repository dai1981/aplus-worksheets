## O campo de futebol
Olhe as linhas do campo. As laterais são **paralelas**: mantêm sempre a mesma distância. A linha de fundo encontra a lateral em ângulo reto: são **perpendiculares**. A linha do meio é paralela às linhas de fundo.

!draw 330 190 ; - 20,20 310,20 310,170 20,170 20,20 G 4 ; - 165,20 165,170 G 3 ; o 165 95 28 S ; - 20,60 60,60 60,130 20,130 G 3 ; - 310,60 270,60 270,130 310,130 G 3 ; o 165 95 3 N | Quantos pares de paralelas você encontra?

## Vocabulário exato
| Retas | Encontro | Símbolo |
| paralelas | nunca, no mesmo plano | r // s |
| concorrentes | em um ponto | |
| perpendiculares | em um ponto, com 90° | r ⊥ s |

Toda perpendicular é concorrente. Nem toda concorrente é perpendicular.

«Não se encontram no papel» não basta: duas retas inclinadas podem se encontrar fora da folha. Imagine-as prolongadas.

E por que «no mesmo plano»? A viga do teto e o rodapé da outra parede nunca se tocam e não são paralelas. No espaço elas se chamam reversas.

## Construir com régua e esquadro
**Perpendicular** a r passando por P:

1. Apoie um lado do ângulo reto do esquadro em r.
2. Deslize até o outro lado passar por P.
3. Trace.

**Paralela** a r passando por P:

1. Encoste um lado do esquadro em r.
2. Encoste a régua em outro lado do esquadro e segure-a firme.
3. Deslize o esquadro pela régua até P e trace.

A régua parada garante que o ângulo não mude.

## Duas propriedades úteis
- Se duas retas são perpendiculares à **mesma** reta, são paralelas entre si. (Como as traves de um gol.)
- Se r é paralela a s, e s é paralela a t, então r é paralela a t.

A menor distância de um ponto a uma reta é medida pela perpendicular. Para atravessar a rua pelo caminho mais curto, vá em ângulo reto.

## Programar o caminho
Uma tartaruga virtual segue comandos.

::: Que figura ela desenha?
? Repita 4 vezes: ande 50, vire 90° à direita.
Cada giro cria um lado perpendicular ao anterior.
O 3º lado é paralelo ao 1º.
= Um quadrado de lado 50
:::

E «repita 2 vezes: ande 80, vire 90°, ande 30, vire 90°»? Um retângulo. Para um triângulo equilátero ela vira 120°, e não 60°: gira pelo lado de fora.

## Planta de cidade
Inventem uma cidade: três avenidas paralelas, quatro ruas perpendiculares a elas e uma avenida transversal. Desenhem só com régua e esquadro. Escrevam as instruções para ir da escola ao hospital como um algoritmo. Outra dupla executa sem ver o mapa. Onde ela chegou?
