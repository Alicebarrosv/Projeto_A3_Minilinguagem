import os
import re

MOSTRAR_PILHA = True  

NUMERO = re.compile(r"[1-9][0-9]*")        
IDENT = re.compile(r"[A-Z]([A-Z0-9_]*[A-Z0-9])?")     


COMANDOS = {
    "INICIO": ("inicio", []),
    "FIM": ("fim", []),
    "SERVIR": ("acao", [("tipo", "opcao", ("RACAO", "AGUA")), ("quantidade", "numero", ())]),
    "LUZ": ("acao", [("dispositivo", "ident", ()), ("estado", "opcao", ("LIGAR", "DESLIGAR"))]),
    "PORTAO": ("acao", [("dispositivo", "ident", ()), ("estado", "opcao", ("ABRIR", "FECHAR"))]),
    "AGUARDAR": ("acao", [("minutos", "numero", ())]),
    "REPETIR": ("abre", [("vezes", "numero", ())]),
    "FIMREPETIR": ("fecha", []),
}


# GERENCIADOR DE ERROS
class Erro(Exception):
    def __init__(self, tipo, mensagem, linha=None):
        self.tipo, self.mensagem, self.linha = tipo, mensagem, linha


def formatar_erro(e):
    onde = f" na linha {e.linha}" if e.linha else ""
    return f"{e.tipo}{onde}: {e.mensagem}"


# LEITOR DE ARQUIVOS
# Cada linha vira um registro (numero, conteudo); linhas vazias tambem tem numero.
def ler_arquivo(caminho):
    try:
        with open(caminho, "rb") as f:
            dados = f.read()
    except OSError:
        raise Erro("Erro de leitura", f"nao foi possivel abrir '{caminho}' (nao existe ou sem permissao).")
    try:
        texto = dados.decode("utf-8-sig")
    except UnicodeDecodeError as e:
        linha = len(re.findall(rb"\r\n|\r|\n", dados[:e.start])) + 1
        raise Erro("Erro de codificacao", "o arquivo nao esta em UTF-8 valido.", linha)
    return list(enumerate(re.split(r"\r\n|\r|\n", texto), start=1))


# PROCESSADOR DE LINHAS
# Tira a indentacao, separa os tokens e descarta linhas vazias (mantendo o numero original).
def processar_linhas(registros):
    return [(n, t.strip(), t.split()) for n, t in registros if t.strip()]


# RECONHECEDOR DE COMANDOS
def reconhecer_comando(n, tokens):
    if tokens[0] not in COMANDOS:
        raise Erro("Erro lexical", f"comando desconhecido '{tokens[0]}' (use maiusculas e sem acento).", n)
    return tokens[0]


# VALIDADOR DE ARGUMENTOS
def validar_argumentos(n, comando, args):
    esperados = COMANDOS[comando][1]
    if len(args) != len(esperados):
        raise Erro("Erro sintatico", f"{comando} exige {len(esperados)} argumento(s), mas recebeu {len(args)}.", n)
    for (nome, tipo, opcoes), valor in zip(esperados, args):
        if tipo == "numero" and not NUMERO.fullmatch(valor):
            raise Erro("Erro lexical", f"'{valor}' nao e um inteiro positivo valido para {nome} de {comando}.", n)
        if tipo == "ident" and not IDENT.fullmatch(valor):
            raise Erro("Erro lexical", f"'{valor}' nao e um identificador valido para {nome} de {comando}.", n)
        if tipo == "opcao" and valor not in opcoes:
            raise Erro("Erro lexical", f"opcao '{valor}' invalida em {comando}; use {' ou '.join(opcoes)}.", n)


# ANALISADOR ESTRUTURAL

def analisar_estrutura(n, categoria, comando, estado):
    pilha = estado["pilha"]
    if estado["encerrou"]:
        raise Erro("Erro de estrutura", f"'{comando}' depois de FIM; ele deve ser a ultima linha.", n)
    if not estado["iniciou"]:
        if categoria != "inicio":
            raise Erro("Erro de estrutura", f"o programa deve comecar com INICIO (encontrado '{comando}').", n)
        estado["iniciou"] = True
    elif categoria == "inicio":
        raise Erro("Erro de estrutura", "INICIO deve aparecer uma unica vez, na primeira linha.", n)
    elif categoria == "acao":
        estado["acoes"] += 1
        if pilha:
            pilha[-1][1] += 1
    elif categoria == "abre":
        pilha.append([n, 0])                                   
    elif categoria == "fecha":
        if not pilha:
            raise Erro("Erro de estrutura", "FIMREPETIR sem REPETIR correspondente.", n)
        abertura, acoes = pilha.pop()                          
        if acoes == 0:
            raise Erro("Erro de estrutura", f"o bloco REPETIR da linha {abertura} nao tem nenhuma acao.", n)
        if pilha:
            pilha[-1][1] += acoes                             
    else:  # fim
        if pilha:
            raise Erro("Erro de estrutura", f"REPETIR aberto na linha {pilha[-1][0]} nao foi encerrado.")
        if estado["acoes"] == 0:
            raise Erro("Erro de estrutura", "o programa precisa ter pelo menos uma acao.", n)
        estado["encerrou"] = True



def validar(caminho):
    linhas = processar_linhas(ler_arquivo(caminho))
    if not linhas:
        raise Erro("Erro de estrutura", "o arquivo esta vazio: nenhum comando encontrado.")
    estado = {"iniciou": False, "encerrou": False, "acoes": 0, "pilha": []}
    for n, texto, tokens in linhas:
        comando = reconhecer_comando(n, tokens)
        validar_argumentos(n, comando, tokens[1:])
        analisar_estrutura(n, COMANDOS[comando][0], comando, estado)
        if MOSTRAR_PILHA:
            print(f"  linha {n:>3} | {texto:<32} | pilha = {[p[0] for p in estado['pilha']]}")
    if not estado["encerrou"]:
        raise Erro("Erro de estrutura", "FIM ausente: o programa nao foi encerrado.")


def resultado(caminho):
    try:
        validar(caminho)
        return "Arquivo valido: todos os comandos respeitam as regras."
    except Erro as e:
        return formatar_erro(e)


print("Informe um arquivo ou uma pasta com varios .txt. Deixe vazio e tecle Enter para sair.")
while True:
    caminho = input("Escreva o caminho do documento de teste: ").strip().strip('"')
    if not caminho:
        break
    if os.path.isdir(caminho):                                   # pasta: valida todos os .txt
        nomes = [n for n in sorted(os.listdir(caminho)) if n.lower().endswith(".txt")]
        validos = 0
        for nome in nomes:
            print(f"--- {nome}")
            msg = resultado(os.path.join(caminho, nome))
            validos += msg.startswith("Arquivo valido")
            print(msg)
        print(f"\n{len(nomes)} arquivo(s) analisado(s): {validos} valido(s), {len(nomes) - validos} com erro."
              if nomes else "Nenhum arquivo .txt encontrado na pasta.")
    else:
        print(resultado(caminho))