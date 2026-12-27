## O bilhete de Júlio César

Conta-se que Júlio César mandava mensagens aos generais trocando cada letra por outra, três casas adiante. Quem interceptasse veria uma sopa. Quem soubesse o «três» leria tudo. Mensagem, método e **chave**: os três ingredientes estão aqui há dois mil anos.

## Cifrar é andar em círculo

E o Z? Depois dele, volta-se ao A. O computador faz isso com o **resto** da divisão por 26.

```py
def cesar(texto, k):
    saida = ""
    for c in texto:
        n = (ord(c) - 65 + k) % 26
        saida = saida + chr(n + 65)
    return saida

print(cesar("ZEBRA", 3))
print(cesar("CHEUD", -3))
---
CHEUD
ZEBRA
```

Para decifrar, a mesma função com a chave negativa.

## Quebrar sem a chave

Dois caminhos. O primeiro é tentar as 25 chaves. O segundo é mais elegante: em português, a letra mais usada costuma ser o **A**, seguido do E e do O. Conte as letras do texto cifrado.

::: Pela frequência
? Em um texto longo cifrado, a letra mais comum é o D. Qual chave tentar primeiro?
O A deve ter virado D.
De A a D são 3 casas.
= chave 3
:::

Funciona em texto longo. Em uma palavra só, pode falhar.

## O problema da entrega

A cifra pode ser ótima, mas… como entregar a chave? Se for pelo mesmo caminho da mensagem, o espião pega as duas. Durante séculos, a resposta foi: encontre-se antes.

Nos anos 1970 surgiu uma ideia que parece truque: **duas** chaves.

!pic chaves_br | A pública fecha. Só a privada abre.

Imagine que você distribui cadeados abertos para o mundo inteiro. Qualquer pessoa fecha uma caixa com o seu cadeado. Só você tem a chavinha.

| | Simétrica | Assimétrica |
| chaves | uma | um par |
| velocidade | alta | baixa |
| dificuldade | entregar a chave | fazer contas pesadas |

O HTTPS usa as duas: a assimétrica para combinar uma chave, a simétrica para o resto da conversa.

## Hash não é cifra

Um **hash** mói o texto em um código de tamanho fixo. Não há volta: não existe chave que «desmoa» a farinha em grão. Sites sérios guardam o hash da sua senha. Quando você entra, eles moem o que digitou e comparam. Por isso um site honesto **não consegue** dizer qual é a sua senha. Se ele manda a antiga por e-mail, fuja.

## De ponta a ponta

Só as duas pontas da conversa têm as chaves. Nem a empresa do aplicativo lê. Mas a proteção é no **caminho**. Se alguém pega o celular desbloqueado, lê tudo.

## Caça à chave

Cifre uma frase de pelo menos 60 letras e pendure na parede da sala. Os colegas têm até sexta-feira para decifrar, por tentativas ou por frequência, e devem explicar o método. Depois compliquem: chave que **muda** a cada letra, seguindo uma palavra combinada, como SOL. A contagem de frequência ainda funciona?
