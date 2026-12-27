## Quando as funções começam a se perder

Um jogo tem dez inimigos. Cada um com posição, energia e velocidade. Trinta listas paralelas depois, ninguém sabe qual energia é de quem. A ideia da **orientação a objetos** é juntar em um só lugar os dados e as ações que mexem neles.

```py
class Tartaruga:
    def __init__(self, nome, x=0):
        self.nome = nome
        self.x = x

    def anda(self, passos):
        self.x = self.x + passos

a = Tartaruga("Pitu")
b = Tartaruga("Zica", 100)
a.anda(7)
print(a.x, b.x)
---
7 100
```

Andou só a Pitu. Cada objeto carrega o próprio x.

## Decifrando o self

Quando você escreve *a.anda(7)*, o Python chama *Tartaruga.anda(a, 7)*. O **self** é simplesmente o objeto que está antes do ponto. Por isso a definição tem um parâmetro a mais que a chamada. Esquecer o *self.* em *self.x* cria uma variável local que morre no fim do método, e o objeto não muda. O programa nem reclama.

## Dois nomes, um objeto

```py
class Caixa:
    def __init__(self):
        self.itens = []

p = Caixa()
q = p
q.itens.append("parafuso")
print(p.itens)
---
['parafuso']
```

A atribuição não copiou a caixa. Copiou a **etiqueta**. Para ter duas caixas, chame *Caixa()* duas vezes.

## Encapsular: a porta do cofre

Se qualquer trecho pode escrever *conta.saldo = −500*, a regra «sem saldo negativo» não existe. Passe toda mudança por um método que confere.

```py
class Conta:
    def __init__(self, inicial):
        self._saldo = inicial

    def saca(self, valor):
        if valor <= 0 or valor > self._saldo:
            return False
        self._saldo -= valor
        return True

c = Conta(100)
print(c.saca(130), c.saca(40), c._saldo)
---
False True 60
```

O sublinhado em *_saldo* é um aviso de boa vizinhança: «não mexa por fora». O Python confia em você; outras linguagens proíbem de fato.

## É um ou tem um?

::: Herança bem usada
? Faz sentido «Ônibus herda de Veículo»? E «Ônibus herda de Motor»?
Um ônibus **é um** veículo: herança.
Um ônibus **tem um** motor: atributo.
= sim para o primeiro, não para o segundo
:::

A classe filha recebe tudo da mãe e pode reescrever um método. O melhor vem depois: quem usa não precisa saber qual é a filha.

```py
class Bicho:
    def voz(self):
        return "..."

class Galo(Bicho):
    def voz(self):
        return "cocoricó"

for b in [Bicho(), Galo()]:
    print(b.voz())
---
...
cocoricó
```

A mesma mensagem, respostas diferentes: **polimorfismo**. Uma cadeia de «se for galo… se for vaca…» desaparece.

## Nem tudo pede classe

Uma conta única cabe em uma função. Classe com um só método, usada uma só vez, é burocracia. Use quando houver **vários exemplares com estado próprio**.

## A pousada

Modelem uma pousada: quartos, hóspedes, reservas. Escrevam primeiro as frases em português e sublinhem substantivos (candidatos a classes) e verbos (candidatos a métodos). Implementem reserva sem sobreposição de datas. Depois a dona avisa: agora há quartos com cozinha, com preço diferente. Quantas linhas **antigas** foi preciso mudar? Quanto menos, melhor era o projeto.
