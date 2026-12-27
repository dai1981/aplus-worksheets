## Desenhe antes de comprar cabo

Uma escola rural vai ganhar internet. Há secretaria, laboratório, biblioteca e um galpão a 200 m. Que equipamentos, onde, com que endereços? Projetar uma rede é responder a isso no papel, porque furar parede custa caro.

!pic rede_escola_br wan,rou,sw,wap | De fora para dentro: internet, roteador, switch, ponto de acesso.

## Cada caixa, uma pergunta

- **Switch:** «em que porta está este aparelho?» Entrega dentro da rede local.
- **Roteador:** «para que rede vai este pacote?» Liga redes diferentes.
- **Ponto de acesso:** «quem quer entrar pelo ar?»

O aparelho que a operadora instala em casa junta os três em uma caixa só. Daí a confusão.

## A máscara separa rua e número

Um IP tem 32 bits. A máscara diz quantos são da **rua** (rede) e quantos sobram para o **número** (host). Em 192.168.5.77/24, a rua é 192.168.5 e o número é 77.

```py
for barra in (24, 26, 28):
    print(barra, 2 ** (32 - barra) - 2)
---
24 254
26 62
28 14
```

Um bit a mais na máscara corta a rede ao meio. Descontam-se dois endereços: o da própria rede e o de avisar a todos.

::: Estão na mesma rede?
? 10.0.3.130/25 e 10.0.3.20/25. Podem conversar sem roteador?
/25 deixa 7 bits para hosts: blocos de 128.
Blocos: 0 a 127 e 128 a 255.
20 está no primeiro, 130 no segundo.
= não: são redes diferentes
:::

## Largura não é rapidez

Um caminhão cheio de HDs na estrada transporta mais dados por segundo que a sua fibra. Mas a **primeira** resposta demora horas. Banda é o tamanho da carga; **latência** é a demora da viagem. Para baixar um filme, importa a banda. Para jogar ou operar a distância, a latência.

Satélite em órbita alta tem latência grande não por defeito, e sim por distância: o sinal sobe e desce dezenas de milhares de quilômetros.

## Topologia e resistência

| Desenho | Se um cabo se rompe… |
| estrela | cai só um aparelho |
| estrela, mas quebra o centro | cai tudo |
| malha | há outro caminho |

Redundância custa dinheiro. Ponha-a onde a queda doeria mais: na saída para a internet, por exemplo.

## Crescer sem recomeçar

Uma rede **escalável** já nasce com portas livres no switch, endereços sobrando e conduíte largo na parede. Perguntar «e se dobrar?» no projeto custa pouco.

## Quando não funciona: de baixo para cima

1. A luz do cabo acende?
2. O aparelho recebeu IP? Endereço que começa com 169.254 indica que o DHCP não respondeu.
3. Alcança o roteador?
4. Alcança um IP de fora?
5. Alcança pelo **nome**? Se só isso falha, é DNS.

Trocar de provedor antes do passo 1 é um clássico.

## O projeto da escola rural

Façam a planta com distâncias. Cabo de cobre comum perde sinal depois de 100 m: como chegar ao galpão? Escolham equipamentos, dividam endereços entre administração e alunos e calculem quantos hosts cada parte comporta. Apresentem a uma pessoa que trabalhe com redes. Que pergunta dela vocês não souberam responder?
