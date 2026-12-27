## Ninguém escreveu a regra

Tente escrever regras para reconhecer um gato em foto. «Tem orelhas pontudas.» E se estiver de costas? No aprendizado de máquina, desiste-se das regras: mostram-se milhares de fotos com a etiqueta certa, e o sistema ajusta números até acertar. O que sai não é uma regra legível. É um **modelo**.

!flow exemplos_com_resposta ; treino ; modelo ; previsão_em_caso_novo | O último quadro é o que importa: casos que ele nunca viu.

## Vizinho parecido, resposta parecida

O método mais honesto para entender a ideia: para classificar uma fruta, procure as **k** mais parecidas e siga a maioria.

```py
frutas = [(150, 7, "maçã"), (170, 8, "maçã"), (120, 18, "banana"), (130, 20, "banana"), (160, 9, "maçã")]

def classifica(peso, comp, k):
    d = sorted(frutas, key=lambda f: (f[0]-peso)**2 + (f[1]-comp)**2)
    nomes = [f[2] for f in d[:k]]
    return max(set(nomes), key=nomes.count)

print(classifica(125, 17, 3))
---
banana
```

Um detalhe revelador: o peso varia dezenas; o comprimento, poucas unidades. Sem ajustar as escalas, o peso decide quase sozinho.

## Decorar não é aprender

Guarde uma parte dos exemplos e **não** a mostre no treino. Um modelo com 99% no treino e 60% no teste decorou as respostas. É o *sobreajuste*, o mesmo do aluno que sabe a lista de exercícios e trava na prova.

## Acurácia pode ser uma armadilha

::: 98% de acerto. Bom?
? De 1.000 exames, 20 são positivos. O modelo responde «negativo» para todos.
Acertos: 980 de 1.000 = 98%.
Doentes encontrados: 0 de 20.
= inútil, apesar da acurácia
:::

Pergunte sempre **quais** erros ele comete. Deixar passar um doente e assustar um saudável não custam o mesmo.

## De onde vem o viés

Um sistema de seleção treinado com contratações antigas aprende as preferências antigas, inclusive as injustas. Retirar a coluna «sexo» ou «raça» não resolve: o bairro ou a escola podem denunciá-las. O modelo não é mau. É um **espelho** com autoridade de máquina, e por isso perigoso.

## Conversar com quem prevê palavras

Os assistentes de texto escolhem a continuação mais plausível. Plausível não é verdadeiro. Daí as **alucinações**: um artigo inexistente, citado com autor e página. Use bem:

| Pedido arriscado | Pedido produtivo |
| «escreva meu trabalho» | «faça-me perguntas sobre o tema» |
| «qual é a lei sobre…?» | «explique este trecho que eu trouxe» |

E não cole dados pessoais, seus ou de outros.

## O que ela não é

Ela não quer, não teme, não sabe que está falando. Imita frases de quem sente. A responsabilidade continua sendo humana: de quem treina, vende, contrata e usa. «Foi o sistema que decidiu» não é resposta.

## Treine com a turma

Escolham duas categorias fáceis de medir: folhas de duas árvores, dois tipos de grão. Meçam 20 exemplares com duas medidas e separem 5 para teste. Façam a classificação por vizinhos à mão, em papel quadriculado, com k = 1 e k = 3. Qual acertou mais? Agora incluam no treino só exemplares **grandes** de uma das espécies e repitam. Vocês acabaram de fabricar um viés.
