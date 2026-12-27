## A pilha de cadernos torta
Uma pilha de 20 cadernos iguais, bem alinhada. Empurre-a de lado: fica torta, inclinada, até curva. O volume mudou? Nenhum caderno saiu. Foi assim que Bonaventura **Cavalieri**, no século XVII, pensou os sólidos: como pilhas de fatias.

**Princípio**: se dois sólidos têm a mesma altura e, em cada nível, fatias de **mesma área**, têm o mesmo volume.

!geo A=0,0 B=2,0 C=2,3 D=0,3 -P=0,1.5 -Q=2,1.5 E=3.5,0 F=5.5,0 G=7,3 H=5,3 -R=4.25,1.5 -S=6.25,1.5 [ABCD] [EFGH] AB BC CD DA EF FG GH HE ~PS | No mesmo nível, cortes iguais. Volumes iguais.

As fatias não precisam ter a mesma forma, só a mesma área. Um círculo de 10 cm² e um quadrado de 10 cm² servem.

## Primeira consequência: oblíquos
Prisma e cilindro inclinados: V = área da base × altura, sendo a altura a distância **perpendicular** entre as bases, não o lado inclinado.

::: Cilindro oblíquo: raio 5 cm, geratriz 20 cm, inclinada 60° com a base
? h = 20 · sen 60° ≈ 17,3 cm
V ≈ 3,14 · 25 · 17,3
= cerca de 1.360 cm³
:::

## Segunda: pirâmides
Duas pirâmides com bases de mesma área e mesma altura têm o mesmo volume. Na altura média, a fatia é a base reduzida com razão {1/2}: área {1/4}, igual nas duas.

Agora corte um prisma triangular em **três** pirâmides. Comparando-as duas a duas, encontram-se sempre bases e alturas iguais. Logo cada uma é {1/3} do prisma. E o **cone** herda o terço: compare-o com uma pirâmide de mesma base em área.

## Terceira: a esfera
Compare uma semiesfera de raio r com um cilindro de raio r e altura r do qual se retirou um cone.

- Na altura x, o corte da semiesfera é um círculo: raio² = r² − x². Área π(r² − x²).
- No outro sólido, uma **coroa**: πr² − πx².

Iguais em cada nível! Então semiesfera = πr³ − {πr³//3} = {2πr³//3}. A esfera inteira: {4πr³//3}.

Três fórmulas, uma única ideia, nenhum «acredite em mim».

## Cuidado com o princípio
| Condição | Se falhar |
| mesma altura | não se pode comparar |
| mesma área em **todos** os níveis | só nas pontas não basta |

Um cone e um cilindro têm a mesma base, mas não as mesmas fatias.

## Fatias na medicina
Uma tomografia mede a área de um órgão em cortes de 5 mm. O volume aproximado: soma das áreas × 5 mm. Se as áreas de cinco cortes de um nódulo são 40, 90, 110, 85 e 30 mm², o volume é perto de 355 × 5 = 1.775 mm³.

## Volume da mão
Usem o método das fatias em uma batata ou pepino torto: cortem fatias de 1 cm, contornem cada uma em papel quadriculado e somem as áreas. Meçam também o volume por deslocamento de água. Qual a diferença? Refaçam com fatias de 0,5 cm. O erro caiu à metade? Um adulto cuida da faca.
