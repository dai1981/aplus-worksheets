## Sentir, decidir, agir. De novo

Um robô não faz uma sequência e acaba. Ele dá voltas, dezenas por segundo, no mesmo ciclo.

!cycle ler_sensores ; decidir ; acionar ; mundo_muda | A ação muda o mundo, e o mundo muda a próxima leitura.

Esse retorno chama-se **realimentação**. Sem ele, um robô que deve andar um metro gira as rodas pelo tempo calculado e torce para que não haja tapete. Com ele, mede quanto andou e corrige.

## Sensor ou atuador?

Pergunte em que direção vai a informação. Do mundo para a placa: sensor. Da placa para o mundo: atuador. O motor com contador de voltas é atuador **e** traz um sensor junto.

!pic robo_br cam,proc,whe,bum | Dois sentem, um decide, um age.

## Medir distância com um grito

O sensor ultrassônico emite um som e espera o eco. O som percorre cerca de 340 m por segundo.

::: Do tempo à distância
? O eco voltou em 0,002 s. A que distância está a parede?
O som percorreu 340 × 0,002 = 0,68 m.
Mas foi **e** voltou: divida por 2.
= 0,34 m, ou 34 cm
:::

Esquecer a volta dobra a distância, e o robô bate.

## A decisão que treme

Regra: «se a luz for menor que 500, acenda a lâmpada». Ao entardecer, a leitura oscila: 499, 501, 498… A lâmpada pisca feito louca. Solução: dois limites.

```py
acesa = False
for luz in [520, 499, 503, 498, 560, 610]:
    if luz < 500:
        acesa = True
    elif luz > 600:
        acesa = False
    print(luz, "acesa" if acesa else "apagada")
---
520 apagada
499 acesa
503 acesa
498 acesa
560 acesa
610 apagada
```

Entre 500 e 600, mantém o que estava. Geladeiras e caixas-d’água usam o mesmo truque.

## Hardware não perdoa

| Sintoma | Suspeite de |
| a placa reinicia quando o motor liga | falta de corrente: alimente o motor à parte |
| o LED não acende | polaridade invertida |
| leitura sempre no máximo | fio solto |

Um LED ligado sem resistor pode queimar. Desligue a energia antes de mexer na fiação. E teste **uma** parte por vez: primeiro só o sensor, mostrando valores na tela; depois só o motor; por último, os dois.

## Simular primeiro

O simulador não queima peças, e nele o erro de lógica aparece limpo. Mas nele o chão é liso, a pilha não cansa e a luz não muda. Passou no simulador? Está pronto para **começar** os testes reais.

## Robô para quem?

Uma ideia técnica só vira projeto quando tem um destinatário. Uma lixeira que avisa quando enche serve ao coletor. Um vaso que se rega serve a quem viaja. Converse antes com essa pessoa.

## Semáforo que escuta pedestre

Projetem um semáforo com botão para um cruzamento perto da escola. Listem sensores, atuadores e estados. Definam o tempo de travessia medindo com pessoas de verdade, inclusive alguém que ande devagar. Montem no simulador ou com LEDs. O que acontece se apertarem o botão dez vezes seguidas? Documentem com fotos, código comentado e a lista do que **deu errado**. É a parte mais útil para a próxima equipe.
