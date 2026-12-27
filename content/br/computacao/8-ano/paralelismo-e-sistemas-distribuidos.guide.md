## Nove cozinheiras não assam um bolo em quatro minutos

Uma cozinheira faz 60 brigadeiros em uma hora. Três fazem em vinte minutos. E o bolo, que passa 40 minutos no forno? Com três cozinheiras… 40 minutos. Certas tarefas se dividem; outras não.

## Duas perguntas

1. As partes **dependem** uma da outra?
2. Juntar os pedaços dá **trabalho**?

| Tarefa | Divide bem? |
| escurecer cada pixel de uma foto | sim: um pixel não olha o outro |
| corrigir 90 provas | sim, uma pilha por pessoa |
| trocar a senha e depois entrar com ela | não: uma espera a outra |

## O tempo que não encolhe

::: Mais processadores, mais ganho?
? Um programa tem 10 s sequenciais e 90 s divisíveis. Quanto leva com 1, 3 e 9 processadores?
1: 10 + 90 = 100 s.
3: 10 + 30 = 40 s.
9: 10 + 10 = 20 s.
= 100 s, 40 s e 20 s
:::

De 3 para 9 processadores, o triplo de máquinas trouxe só metade do tempo. E mesmo com um milhão, nunca ficaria abaixo dos **10 s** sequenciais.

!graph 20 100 1:100 3:40 9:20 30:13 | Tempo em segundos: no começo cai depressa, depois quase nada.

## Quem espera quem

Dois caixas atualizam o mesmo saldo de R$ 100. Os dois leem 100. Um soma 50 e grava 150. O outro tira 20 e grava 80. Cadê os 50? Chama-se **condição de corrida**: o resultado depende de quem chega antes. A solução é pôr uma **trava**: enquanto um mexe, o outro espera.

## Vários computadores, um serviço só

Em um **sistema distribuído** as máquinas estão ligadas pela rede e podem ficar em cidades diferentes. Por que fazer isso?

- **Aguentar o movimento:** na inscrição do vestibular, milhares entram juntos.
- **Resistir a falhas:** se uma cai, outra responde.
- **Ficar perto:** o vídeo sai de um servidor da sua região.

O preço: a rede atrasa, e as cópias podem discordar por um instante. É por isso que uma curtida às vezes aparece no celular e não aparece no computador.

## Redundância não é desperdício

Guardar três cópias parece exagero até o dia do incêndio. Mas três cópias na **mesma sala** são quase uma só. O que protege é a distância.

## Computação emprestada

Alguns projetos científicos pedem o tempo ocioso de computadores comuns. Cada um analisa um pedacinho e devolve o resultado. É um supercomputador feito de voluntários.

## Fábrica de aviõezinhos

Tarefa: 12 aviões de papel iguais, cada um numerado e com a data escrita por uma única caneta. Cronometrem com 1, 2 e 4 pessoas. Marquem os tempos em um gráfico. Onde se formou a fila? Mudem a organização para reduzir a espera e tentem de novo. A caneta era a parte sequencial.
