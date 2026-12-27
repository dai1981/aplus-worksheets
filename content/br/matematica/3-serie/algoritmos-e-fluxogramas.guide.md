## Instruções que não deixam dúvida
«Cozinhe até ficar bom» serve para uma avó, não para uma máquina. Um **algoritmo** precisa ser finito, preciso e executável. Euclides escreveu um há 2.300 anos, e ele ainda roda nos nossos computadores.

## Símbolos combinados
| Forma | Significado |
| oval | início ou fim |
| paralelogramo | entrada ou saída |
| retângulo | ação, cálculo |
| losango | pergunta de sim ou não |

!chart Início ; /Leia_a_média ; ?média_≥_6 => Escreva_aprovado => Escreva_recuperação ; Fim | Todo losango tem duas saídas, sempre identificadas.

## As três estruturas
**Sequência, decisão, repetição.** Com elas se escreve qualquer programa.

## Euclides, passo a passo
1. Leia a e b.
2. Enquanto b ≠ 0: r recebe o resto de a ÷ b; a recebe b; b recebe r.
3. Escreva a.

Execute **à mão**, com uma linha por volta:

| a | b | r |
| 252 | 90 | 72 |
| 90 | 72 | 18 |
| 72 | 18 | 0 |
| 18 | 0 | |

MDC: 18. A tabela de rastreio é a melhor ferramenta para entender e para achar erros.

«a recebe b» e «b recebe r» **nessa ordem**. Se trocar, o valor de b se perde antes de ser usado.

## Laços que não terminam
«Enquanto x ≠ 10: some 3 a x», com x = 0. 3, 6, 9, 12… Nunca acaba! Prefira x < 10. Toda repetição precisa de algo que **mude** e de uma condição que um dia seja falsa.

## Acumular e contar
::: Média de n números
? soma ← 0; i ← 0
Enquanto i < n: leia x; soma ← soma + x; i ← i + 1
Escreva soma ÷ n
= e se n = 0? Falta uma decisão antes.
:::

Bons algoritmos pensam nos casos extremos.

## Maior de uma lista
Comece com o **primeiro** elemento como maior, não com 0. Se a lista só tem negativos, o 0 daria resposta errada.

## Dois algoritmos, a mesma resposta
Somar de 1 a n: repetir n vezes, ou calcular n(n + 1) ÷ 2 em uma linha. Para n = 1 bilhão, segundos contra nada.

Buscar em uma lista ordenada: um por um, até 1.000.000 de passos; cortando ao meio, **20**. Eficiência é matemática, não velocidade da máquina.

## Problemas sem algoritmo rápido
A menor rota que visita 30 cidades: ninguém conhece um método eficiente que garanta a melhor. Empresas usam rotas «boas o bastante». Saber o que é difícil também é conhecimento.

## Robô de carne e osso
Escrevam o algoritmo para dobrar um avião de papel ou escovar os dentes. Uma pessoa faz o papel de robô e segue **literalmente**. Anotem cada mal-entendido e corrijam. Depois desenhem o fluxograma de um caixa eletrônico: senha com até três tentativas, saldo, saque com cédulas de 100, 50, 20 e 10. Testem com os valores 60, 80 e 35.
