## Um mapa do tamanho do país

Um conto famoso imagina um império que fez um mapa em escala real, perfeito e inútil. Modelar é o contrário: **escolher o que esquecer**. Todo modelo está errado em alguma coisa. A pergunta é se ele serve para a decisão que você precisa tomar.

## O açude da comunidade

Pergunta: a água dura até as chuvas? O que entra no modelo: volume, consumo, evaporação. O que fica fora: a cor da água, os peixes.

!pic simulacao_br | O esqueleto é sempre o mesmo, seja epidemia ou açude.

```py
volume = 900
mes = 0
while volume > 200:
    evaporou = 0.05 * volume
    volume = volume - 80 - evaporou
    mes = mes + 1
print(mes, round(volume))
---
7 146
```

**Estado:** o volume, que muda. **Parâmetros:** 80 de consumo e 5% de evaporação, que ficam fixos naquela rodada. A distinção organiza tudo: o estado é o que você observa; o parâmetro é o que você pergunta «e se?».

## E se…?

Se o consumo caísse para 60? Troque **um** parâmetro por vez, senão não saberá quem causou o efeito. Fazer isso de forma sistemática chama-se análise de sensibilidade. O parâmetro que mais mexe no resultado merece ser medido com mais cuidado.

::: Porcentagem e valor fixo
? No primeiro mês, partindo de 900, quanto resta?
Evaporação: 0,05 × 900 = 45.
900 − 80 − 45 = 775.
= 775
:::

No mês seguinte a evaporação é 5% de 775, e não de 900. Aplicar sempre a taxa ao valor inicial é o erro mais frequente.

## Passo grande, passo pequeno

Atualizar uma vez por mês supõe que tudo acontece de uma vez no fim do mês. Com passos diários, o resultado muda um pouco. Se ao reduzir o passo a resposta muda **muito**, o passo antigo era grosseiro.

## Quando o acaso entra

Chuva não tem hora marcada. Sorteamos. Uma rodada sozinha não diz nada: rode mil vezes e fale em **chance**. «Em 830 de 1.000 rodadas a água bastou» é uma resposta honesta, bem melhor que «vai bastar».

Use uma *semente* fixa no sorteio, para que outra pessoa consiga repetir o seu resultado.

## Validar é tentar derrubar

Alimente o modelo com dados do ano passado e veja se ele «prevê» o que já aconteceu. Se errar, não ajuste os números até combinar: descubra o que faltou. E não estique o modelo além de onde foi testado. Crescimento de 20% ao mês, prolongado por dez anos, produz mais coelhos que planeta.

## Simular a fila da cantina

Meçam durante uma semana: de quanto em quanto tempo chega alguém, quanto demora o atendimento. Façam a simulação com um atendente e com dois. Comparem a espera média com a medida de verdade. Depois proponham uma mudança à cantina, dizendo o que o modelo **não** levou em conta. Quem fura fila entrou na conta?
