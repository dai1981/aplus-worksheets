## O caderno da merenda

Dona Célia anota há anos quantas refeições serve por dia. O caderno responde «quantas foram ontem?». Não responde «às sextas sobra mais?». Os dados estão ali; falta **organizá-los para perguntas**. Ciência de dados é esse percurso.

!flow perguntar ; coletar_e_limpar ; analisar ; comunicar | A pergunta vem primeiro. Coletar tudo «para ver o que dá» quase nunca dá.

## Uma tabela que aceita perguntas

| dia | servidas | sobra_kg |
| seg | 310 | 4 |
| qui | 335 | 3 |
| sex | 240 | 11 |

Regras de uma tabela sadia: uma linha por ocorrência, uma coluna por atributo, **um** valor por célula. «310 (com visita)» estraga a coluna. A visita merece coluna própria.

## Perguntar em SQL

Leia uma consulta na ordem em que o banco pensa, não na que está escrita: **de onde** (FROM), **quais linhas** (WHERE), **em que grupos** (GROUP BY), **o que mostrar** (SELECT).

```sql
SELECT dia, AVG(sobra_kg)
FROM merenda
WHERE servidas > 0
GROUP BY dia;
```

O WHERE filtra **antes** de agrupar. Assim, os feriados, com zero refeições, não derrubam a média.

## Limpar é metade do trabalho

«sex», «Sexta» e «SEXTA » são, para a máquina, três dias diferentes. Há também o valor ausente: vazio não é zero. Trocar vazio por zero inventa um dia em que ninguém comeu.

## Média mente, mediana avisa

::: Um valor fora da curva
? Sobras em kg: 3, 4, 4, 5, 34 (faltou luz). Média ou mediana?
Média: 50 ÷ 5 = 10.
Mediana: em ordem, a do meio é 4.
= a mediana, 4 kg, descreve melhor um dia comum
:::

O 34 não deve ser apagado: deve ser **explicado**. Às vezes o valor estranho é a descoberta.

## Correlação não é causa

Nos dias de mais sobra, choveu. A chuva estraga a comida? Não: a chuva faz faltar gente. Entre duas coisas que andam juntas pode haver uma terceira escondida. Antes de escrever «causa», procure outra explicação.

## Gráfico certo para cada pergunta

| Quero mostrar | Use |
| comparação entre dias | barras |
| mudança ao longo do ano | linha |
| relação entre duas medidas | pontos |
| partes de um todo, poucas | setores |

## Banco não é planilha grande

Na planilha, qualquer um muda uma célula e ninguém percebe. O banco controla quem pode alterar, recusa valores impossíveis, atende muitas pessoas ao mesmo tempo e desfaz a operação que falhou no meio.

## Dados da própria escola

Formulem **uma** pergunta que interesse à direção: consumo de água, atrasos, empréstimos da biblioteca. Coletem por duas semanas, sem dados que identifiquem pessoas. Limpem, analisem e respondam em um parágrafo, um número e um gráfico. Terminem com a frase: «os nossos dados **não** permitem concluir que…». É ela que mostra maturidade.
