## A bifurcação

Você está na trilha. À esquerda, ponte. À direita, rio raso. A placa diz: «**se** choveu, vá pela ponte; **senão**, atravesse o rio». O algoritmo tem dois caminhos, mas cada caminhante segue **um**.

!chart Início ; ?Choveu_hoje => vá_pela_ponte => atravesse_o_rio ; Chegou! | A pergunta só aceita sim ou não.

## As três peças

- a **condição**: uma pergunta de sim ou não;
- o bloco do **se**: o que fazer quando é sim;
- o bloco do **senão**: o que fazer quando é não.

O «senão» às vezes não existe. «Se estiver com sede, beba água.» Sem sede? Não faça nada e siga em frente.

## O problema do «igual»

Uma placa diz: «brinquedo para quem tem **mais de** 1,20 m». E quem tem exatamente 1,20 m? Fica de fora. Se a placa dissesse «1,20 m **ou mais**», entraria.

| Símbolo | Lê-se | 6 passa? |
| > 6 | maior que 6 | não |
| ≥ 6 | maior ou igual a 6 | sim |

Teste sempre com o número da **fronteira**. É nele que os erros se escondem.

## Vários caminhos

::: Ingresso do circo
? Até 5 anos, grátis. De 6 a 12, R$ 10. Acima disso, R$ 20. Quanto paga quem tem 12?
Tem 5 ou menos? Não.
Tem 12 ou menos? Sim. Pare aqui.
= R$ 10
:::

As perguntas são feitas **em ordem**. Quando uma dá sim, as outras nem são olhadas.

## Com blocos

```blocks
leia a nota
se nota for 6 ou mais
  diga "Aprovado"
senão
  diga "Vamos estudar mais"
diga "Até logo"
```

Quem ouve o «até logo»? Todo mundo! Ele está fora da seleção.

## Seleção com repetição

O robô que limpa o chão junta as duas ideias: *repita sempre: se há parede, vire; senão, ande*. A pergunta é feita de novo a cada passo.

## Escreva o manual do guarda-chuva

Faça um algoritmo que decida o que vestir. Ele deve ter pelo menos **duas** perguntas, como «está abaixo de 20 graus?» e «vai chover?». Desenhe o fluxograma. Teste com quatro dias diferentes: frio e seco, frio e chuvoso, quente e seco, quente e chuvoso. Algum caminho ficou sem resposta?
