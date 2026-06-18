def group_anagrams(words: list[str]) -> list[list[str]]:
    agrupacao = {}
    for palavra in words:
        chave = sorted(palavra)
        if chave not in agrupacao:
            agrupacao[chave] = []
        agrupacao[chave].append(palavra)
    return list(agrupacao.values())
   
    
