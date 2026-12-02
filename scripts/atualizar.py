def calcular_pib_per_capita_oficial():
    """
    Calcula o PIB per capita oficial em R$ correntes:
    PIB anual corrente (BCB SGS 1207, em R$ unidades) dividido pela
    População residente IBGE (BCB SGS 21774, divulgada em mil habitantes -> multiplicada por 1.000).
    """
    pib_anual_pontos = buscar_bcb(1207)      # PIB anual em R$ correntes (unidades)
    pop_mil_pontos = buscar_bcb(21774)       # População IBGE (em milhares de habitantes)

    pop_por_ano = {}
    pontos_pop = []
    for iso, val_mil in pop_mil_pontos:
        ano = int(iso[:4])
        hab = round(val_mil * 1000)
        pop_por_ano[ano] = hab
        pontos_pop.append([f"{ano}-12-31", float(hab)])

    pontos_per_capita = []
    for iso, pib_reais in pib_anual_pontos:
        ano = int(iso[:4])
        anos_disp = [a for a in pop_por_ano.keys() if a <= ano]
        if not anos_disp:
            continue
        pop = pop_por_ano[max(anos_disp)]
        if pop > 0:
            per_capita = round(pib_reais / pop, 2)
            pontos_per_capita.append([f"{ano}-12-31", per_capita])

    serie_pop = {
        "id": "populacao_ibge",
        "nome": "População Brasileira (IBGE)",
        "unidade": "hab.",
        "fonte": "IBGE / BCB (SGS 21774)",
        "frequencia": "anual",
        "casas": 0,
        "pontos": pontos_pop,
    }

    serie_pib_pc = {
        "id": "pib_per_capita",
        "nome": "PIB per capita (R$ correntes)",
        "unidade": "R$",
        "fonte": "PIB Corrente (BCB 1207) ÷ População (IBGE/BCB 21774)",
        "frequencia": "anual",
        "casas": 2,
        "pontos": pontos_per_capita,
    }

    return serie_pop, serie_pib_pc
