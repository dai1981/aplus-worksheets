## Você dirige sem abrir o capô

Volante, pedais, câmbio. Quem dirige conhece esses comandos e mais nada. O motor pode ser a álcool, a gasolina ou elétrico: o volante continua virando para o mesmo lado. **Abstração** é isso: mostrar o que importa para quem usa e esconder o resto atrás de uma fronteira estável.

Essa fronteira, em software, é a **interface** ou **API**: o que se pode pedir, com que dados, e o que volta.

## Da ideia ao código, em degraus

!steps o quê ; quais partes ; como cada parte ; código | Cada degrau acrescenta detalhe e tira liberdade.

Tomemos «avisar quem está com livro atrasado».

1. **O quê:** dada a lista de empréstimos, produzir os avisos.
2. **Quais partes:** calcular o atraso; escolher os atrasados; escrever a mensagem.
3. **Como:** atraso = hoje − data combinada, e só conta se for positivo.
4. **Código.**

```py
def atraso(hoje, combinado):
    return max(0, hoje - combinado)

def atrasados(emprestimos, hoje):
    lista = []
    for nome, dia in emprestimos:
        if atraso(hoje, dia) > 0:
            lista.append(nome)
    return lista

print(atrasados([("Ivo", 12), ("Nara", 20)], 15))
---
['Ivo']
```

Pular direto para o degrau 4 é tentador. O custo aparece quando o cliente diz «mas domingo não conta».

## O contrato

Uma função documentada é um contrato: *se você me der isto, eu devolvo aquilo*. O comentário bom diz **o que** ela faz e em que condições, não repete o código em português.

| Fraco | Útil |
| «subtrai hoje menos combinado» | «dias de atraso; 0 se estiver em dia» |

## Parametrizar na medida

::: Rígida ou geral demais?
? A biblioteca vizinha tolera 2 dias. Como adaptar sem copiar tudo?
O que mudou: a tolerância.
Acrescente um parâmetro com valor padrão 0.
Quem já usava não precisa mudar nada.
= def atraso(hoje, combinado, tolerancia=0)
:::

Mas uma função com doze parâmetros já não abstrai nada. Quando isso acontece, provavelmente são várias.

## Biblioteca alheia: três perguntas

1. **Serve?** Leia a documentação e teste um caso pequeno.
2. **Está viva?** Quando foi a última atualização? Falhas são corrigidas?
3. **Posso?** Software livre também tem licença. Umas pedem só crédito; outras exigem que o seu programa também seja aberto.

Cada dependência traz comodidade e um risco: se ela quebra, você quebra junto.

## Abstrações vazam

Uma função de ordenar esconde o método. Ótimo, até a lista ter dez milhões de itens e o programa parar. Aí é preciso olhar embaixo do capô. Quem conhece um nível **abaixo** daquele em que trabalha resolve problemas que os outros só lamentam.

## Módulo a quatro mãos

Em duplas: um escreve só os **contratos** de três funções sobre um tema do cotidiano, como uma feira ou um campeonato. O outro implementa sem fazer perguntas. Depois testem juntos. Cada dúvida que surgiu era uma falha do contrato. Reescrevam-no até que uma terceira pessoa consiga usar o módulo só com a documentação.
