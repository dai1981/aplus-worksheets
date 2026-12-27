## «Funciona na minha máquina»

Frase célebre, dita por quem testou com os próprios dados, no próprio computador, sabendo onde clicar. Avaliar software é sair desse conforto.

## Uma ficha para o aplicativo do ônibus

Imagine o aplicativo da empresa de ônibus da sua cidade. Pergunte por característica:

| Característica | Pergunta concreta |
| usabilidade | minha avó acha o horário sem ajuda? |
| desempenho | abre em quanto tempo no 3G? |
| confiabilidade | quantas vezes caiu este mês? |
| segurança | guarda meus trajetos? de que jeito? |
| manutenção | uma linha nova exige refazer tudo? |
| portabilidade | roda em aparelho de cinco anos? |

«É bom» não é avaliação. «Abriu em 2,1 s em nove de dez tentativas» é.

## Métrica boa e métrica boba

Uma métrica precisa ser medida igual por duas pessoas e mudar quando a qualidade muda. Número de linhas de código falha nas duas intenções: um programa longo pode ser pior.

::: Ler a taxa de sucesso
? 20 pessoas tentaram comprar o bilhete. 14 conseguiram; delas, 5 pediram ajuda. O que relatar?
Concluíram: 14 ÷ 20 = 70%.
Sem ajuda: 9 ÷ 20 = 45%.
= as duas: 70% concluem, só 45% sozinhas
:::

O segundo número é o que manda redesenhar.

## Três redes de proteção

- **Teste de unidade:** cada função isolada. Rápido, automático, roda a toda hora.
- **Teste de integração:** as partes conversando.
- **Teste com usuários:** a pessoa e a tela. Lento e insubstituível.

```py
def desconto(preco, pct):
    return round(preco * (100 - pct) / 100, 2)

assert desconto(80, 25) == 60
assert desconto(80, 0) == 80
assert desconto(0, 50) == 0
print("tudo certo")
---
tudo certo
```

O *assert* fica calado se dá certo e grita se dá errado. Os casos escolhidos não são aleatórios: um comum e dois de fronteira. E pct = 120? O programa devolveria preço negativo. O teste que **falta** costuma ser o mais importante.

## O teste que encontra não garante

Testar mostra a presença de defeitos, nunca a ausência. Em um jogo, aceitamos o risco. Em um equipamento de hospital, exigem-se provas, revisões e registro de tudo. O rigor deve ser proporcional ao dano possível.

## Qualidades que brigam

Mais segurança costuma significar mais um passo no login, e a usabilidade reclama. Mais desempenho pode deixar o código difícil de manter. Avaliar é também **decidir prioridades** e escrevê-las antes de começar.

## Laudo técnico

Escolha um aplicativo público: do estado, da prefeitura ou da escola. Defina quatro tarefas típicas e observe três pessoas de idades diferentes, em silêncio. Meça tempo, erros e pedidos de ajuda. Escreva um laudo de uma página com **três** melhorias em ordem de prioridade, cada uma apoiada em um número. Envie-o ao órgão responsável: serviços públicos têm ouvidoria.
