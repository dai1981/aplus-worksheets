## Três maneiras de um prontuário dar errado

No hospital, um vizinho curioso **lê** o prontuário. Um erro **altera** a dose. Na emergência, o sistema está **fora do ar**. Três desastres, um para cada pilar:

| Pilar | Violado quando… |
| confidencialidade | lê quem não devia |
| integridade | muda o que não devia |
| disponibilidade | falta quando é preciso |

Repare que eles puxam para lados opostos. Trancar tudo protege o segredo e atrapalha a emergência. Segurança é equilíbrio, não muralha.

## Quem é você? O que pode?

**Autenticação** vem primeiro, na portaria. **Autorização** vem depois, em cada porta. O enfermeiro prova quem é e, mesmo assim, não pode mudar a folha de pagamento. Dê a cada pessoa só o necessário: é o princípio do **menor privilégio**. Se a conta dele for roubada, o estrago é menor.

Os fatores de autenticação são de três famílias: algo que você **sabe**, algo que você **tem**, algo que você **é**. Senha mais pergunta secreta são dois da mesma família. Não valem como dois fatores.

## Conferir a integridade

```py
import hashlib
a = hashlib.sha256(b"dose: 5 mg").hexdigest()
b = hashlib.sha256(b"dose: 50 mg").hexdigest()
print(a == b)
print(len(a), len(b))
---
False
64 64
```

Uma letra mudou e o resumo inteiro é outro, sempre do mesmo tamanho. Guardando o resumo em lugar seguro, descobre-se a adulteração.

## Risco = chance × estrago

::: Onde gastar primeiro?
? A: chance 0,5 por ano, prejuízo de R$ 2.000. B: chance 0,02, prejuízo de R$ 200.000.
A: 0,5 × 2.000 = 1.000 por ano.
B: 0,02 × 200.000 = 4.000 por ano.
= em B, embora pareça raro
:::

O barulhento nem sempre é o perigoso.

## A novidade também ataca

Uma voz clonada com poucos segundos de áudio liga pedindo dinheiro. Um vídeo põe o diretor ordenando uma transferência. A defesa não é técnica, é de **procedimento**: desligar e ligar de volta para o número conhecido; combinar em família uma palavra que ninguém publica.

## Privacidade não é ter algo a esconder

Você fecha a porta do banheiro e não está cometendo crime. Dados inofensivos, juntos, revelam rotina, saúde, religião. Minimizar é a melhor defesa: **dado que não foi coletado não vaza**. Vale para quem programa: precisa mesmo da data de nascimento, ou basta saber se é maior de idade?

## Aconteceu. A quem recorrer?

- Crime ou ameaça: delegacia, de preferência a especializada, com provas salvas.
- Violação de direitos humanos ou de crianças na rede: **SaferNet Brasil** e **Disque 100**.
- Empresa que trata mal seus dados: a própria empresa primeiro, depois a **ANPD**.
- Conta invadida: os canais da plataforma.

Registre antes de apagar: captura de tela com data, endereço da página, nome do perfil.

## Plano de resposta em uma folha

Escolham uma organização pequena: o grêmio, uma ONG, a loja de alguém. Listem os dados que ela guarda, três ameaças, o risco de cada uma e a medida mais barata que reduz a maior. Escrevam também o que fazer na **primeira hora** depois de um incidente e quem telefona para quem. Ensaiem uma vez. O plano sobreviveu ao ensaio?
