import pandas as pd


def calcular_elo(df, K=32, inicial=1500):
    df = df.sort_values(["fecha", "match_id"])
    ratings = {}
    elo_a, elo_b = [], []

    for fila in df.itertuples():
        ra = ratings.get(fila.equipo_a_id, inicial)
        rb = ratings.get(fila.equipo_b_id, inicial)
        elo_a.append(ra)
        elo_b.append(rb)

        esperado_a = 1 / (1 + 10 ** ((rb - ra) / 400))
        ratings[fila.equipo_a_id] = ra + K * (fila.gana_a - esperado_a)
        ratings[fila.equipo_b_id] = rb + K * ((1 - fila.gana_a) - (1 - esperado_a))

    return pd.Series(elo_a, index=df.index), pd.Series(elo_b, index=df.index), ratings


def elo_en_fecha(df, fecha, K=32, inicial=1500):
    _, _, ratings = calcular_elo(df[df["fecha"] < fecha], K=K, inicial=inicial)
    return pd.Series(ratings)
