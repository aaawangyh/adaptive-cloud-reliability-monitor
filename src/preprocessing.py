def transform(df):
    return df.pivot(index="time",columns="service",
                    values=["cpu","latency","error"]).fillna(0)