## «Alô?» «Alô, quem fala?»

Ninguém atende o telefone e começa pelo meio da conversa. Há um ritual: alô, apresentação, assunto, tchau. Se cada um inventasse o seu, ninguém se entenderia. Um **protocolo** é esse ritual, combinado entre máquinas.

## Uma carta em quatro mãos

Nenhum protocolo faz tudo. Eles trabalham em **camadas**, e cada uma só conversa com a vizinha.

!pic camadas_br x | Quem envia desce; quem recebe sobe.

| Protocolo | Na carta seria… |
| HTTP | o texto do pedido |
| TCP | o registro com aviso de recebimento |
| IP | o endereço no envelope |

A vantagem? Trocar o Wi-Fi pelo cabo não obriga a mudar o navegador. Cada camada pode melhorar sozinha.

## O DNS, a agenda de contatos

Você sabe de cor o número de telefone dos seus amigos? Provavelmente não: procura pelo nome. O **DNS** faz isso com sites. Digita-se o nome, ele devolve o endereço IP.

!flow digitar_o_nome ; perguntar_ao_DNS ; receber_o_IP ; pedir_a_página | O DNS não guarda a página. Guarda só onde ela está.

Um endereço IP comum tem quatro números de 0 a 255, como 192.0.2.17. Se aparecer 192.0.2.300, algo está errado: 300 não cabe em um byte.

## Com ou sem aviso de recebimento

O **TCP** confere tudo: numera, espera confirmação, reenvia. Ótimo para páginas e documentos. O **UDP** manda e segue em frente, sem conferir. Ótimo para jogos e chamadas, em que chegar **já** vale mais que chegar completo.

::: Qual escolher?
? Um aplicativo envia a prova do aluno para a professora. TCP ou UDP?
Uma questão perdida seria um desastre.
Meio segundo a mais não incomoda ninguém.
= TCP
:::

## O S que faz diferença

HTTP é cartão-postal: quem pega no caminho lê. HTTPS é envelope lacrado. O cadeado diz que a conversa está **cifrada** e que você fala com o dono daquele endereço. Ele **não** diz que o dono é honesto! Um site golpista também consegue cadeado. Leia o endereço letra por letra.

## Quem decide as regras?

Os protocolos da internet são públicos. Grupos internacionais discutem e publicam. Por isso um celular de uma marca conversa com um servidor de outra. Imagine se cada fabricante tivesse a sua internet particular…

## Protocolo de papel

Em trios: um navegador, um DNS, um servidor. O navegador só pode falar por bilhetes. Escrevam antes as regras: como começa um pedido, como o servidor responde se não acha a página, como se termina. Testem. Depois um quarto colega entra **sem conhecer** as regras. Em que momento a conversa trava?
