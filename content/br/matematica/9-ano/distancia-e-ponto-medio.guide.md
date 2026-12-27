## Resgate por coordenadas
Um barco pede socorro em (2, 3). A lancha está em (10, 9). A unidade da carta é 1 km. Qual a distância em linha reta? Nenhuma régua à vista, só números.

Desenhe o triângulo: 8 para o lado, 6 para cima.

!geo A=2,3 B=10,9 P=10,3 AB:d ~AP ~PB AP:8 PB:6 <APB:90° | A distância é a hipotenusa.

d² = 8² + 6² = 100. **d = 10 km**.

## A fórmula é Pitágoras com sotaque
d = √((x₂ − x₁)² + (y₂ − y₁)²)

Não importa quem é o primeiro ponto: a diferença fica ao quadrado. Com negativos, use parênteses.

::: De (−3, 2) a (2, −10)
? Δx = 2 − (−3) = 5
Δy = −10 − 2 = −12
25 + 144 = 169
= 13
:::

Calcular 2 − 3 = −1 seria perder um sinal e 4 unidades.

## Caminhos retos são simples
(4, 1) e (4, 9): mesma abscissa. Distância 8. Não precisa de raiz.

## Ponto médio: a média
A meio caminho entre 2 e 10 está o 6. Entre 3 e 9, também 6. O encontro do barco e da lancha seria em (6, 6).

M = ({x₁ + x₂//2}, {y₁ + y₂//2}). **Some** e divida. Subtrair e dividir dá metade da distância, não o ponto.

::: A outra ponta
? M(3, −1) é o ponto médio de AB, com A(−2, 4).
De A até M: + 5 e − 5. Repita a partir de M.
= B(8, −6)
:::

## Investigar figuras
::: Que triângulo é A(1, 1), B(7, 1), C(4, 5)?
? AB = 6
AC = √(9 + 16) = 5
BC = √(9 + 16) = 5
= isósceles
:::

Perímetro: 16. Altura: do ponto médio de AB, (4, 1), até C: 4. Área: 6 × 4 ÷ 2 = 12.

**É retângulo?** Some os dois menores quadrados e compare com o maior: 25 + 25 = 50 ≠ 36. Não.

**É paralelogramo?** Compare os pontos médios das diagonais: se coincidem, é.

## Distância iguais
Os pontos à distância 5 da origem satisfazem x² + y² = 25: uma circunferência. (3, 4), (−4, 3), (0, −5) estão nela. (4, 4) está fora, porque 32 > 25.

## A distância do táxi
Em ruas quadriculadas ninguém anda em diagonal. De (2, 3) a (10, 9) um táxi roda 8 + 6 = 14, e não 10. As duas distâncias são úteis: uma para drones, outra para carros.

## Tesouro de três pistas
Escondam um ponto de coordenadas inteiras. Deem três pistas: «estou a 5 de (0, 0)», «estou a √13 de (1, 1)»… Outra dupla descobre com compasso e confirma com a fórmula. Quantas pistas são necessárias? É assim que o GPS trabalha, com distâncias até satélites. Expliquem por que duas não bastam.
