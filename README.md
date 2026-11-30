# Projeto_A3_Minilinguagem
Construção e validação de uma minilinguagem

## LINGUAGEM CUIDAPET  

A CuidaPet é uma linguagem de comandos para programar a rotina de cuidados de um 
cachorro quando o dono não está em casa: servir ração ou água, ligar/desligar a luz do 
quintal, abrir/fechar o portão do quintal e esperar entre as tarefas. O programa 
(validador) só confere se o arquivo está escrito direito. Ele NÃO executa os comandos, 
não lê sensor e não verifica se o dispositivo existe.

## REGRAS GERAIS  
- Um comando por linha, argumentos separados por um ou mais espaços. 
- Linhas vazias e espaços no começo da linha são ignorados.
- Comandos em MAIÚSCULAS e SEM ACENTO (INÍCIO ou RAÇÃO dão erro).
- INICIO é a primeira linha não vazia e FIM é a última, cada um uma única vez.
- O programa precisa ter pelo menos uma ação, e cada bloco REPETIR também (ações 
de blocos internos contam para o bloco externo).
- Não existe comentário, texto entre aspas, variável, cálculo ou condição.

## COMANDOS 
| COMANDOS | SIFNIFICADO |
| --- | --- |
| INICIO | início do programa, sem argumentos |       
| FIM    | fim do programa, sem argumentos    |  
| SERVIR | despeja ração ou água. Argumentos: tipo (RACAO ou AGUA) e quantidade (número). Ex.: SERVIR RACAO 200 |     
| LUZ    | liga/desliga a luz do quintal. Argumentos: identificador e estado (LIGAR ou DESLIGAR). Ex.: LUZ LUZ_QUINTAL LIGAR |
| PORTAO | abre/fecha o portão. Argumentos: identificador e estado (ABRIR ou FECHAR).  Ex.: PORTAO PORTAO_QUINTAL ABRIR |
| AGUARDAR |  espera um tempo em minutos. Argumento: número.  Ex.: AGUARDAR  240 |
| REPETIR | abre um bloco de repetição. Argumento: número de vezes.  Ex.: REPETIR 3  |       
| FIMREPETIR | fecha o bloco, sem argumentos |

# LINKS

[SLIDE](https://prezi.com/view/0oj4CcS2mqsNWYh5zZc1Pum?referral_token=ct_aNblnB3FN)

[CÓDIGO](https://onecompiler.com/python/45ansuvem)

[JFLAP-IDENTIFICADORES](IDENTIFICADORES.jpeg)


[JFLAP-NUMEROS](NUMEROS.jpeg)
       

     
       
