def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for faixa in faixas:
        if faixa['codigo'] == codigo:
            return  'Registro'
    return None


def minutos_restantes(faixas):
    soma_minutos = 0
    for faixa in faixas:
        if faixa['tocada'] == False:
           soma_minutos += faixa['minutos'] 
    return soma_minutos

def registrar(faixas, texto):
    novo_texto = texto.strip()
    novo_texto = novo_texto.upper() 

    if novo_texto == "":
        return 'Vazio'
    else:
        for faixa in faixas:
            if faixa['titulo'] == novo_texto:
                if faixa['tocada']:
                    return 'repetida'
            return 'ok'


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#
