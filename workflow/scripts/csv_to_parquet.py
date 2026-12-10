import polars as pl
df = pl.read_csv(snakemake.input[0], has_header=False, schema = {
    "sepal_length": pl.Float64,
    "sepal_width": pl.Float64,
    "petal_length": pl.Float64,
    "petal_width": pl.Float64,
    "species": pl.Utf8
}).drop_nulls()
df.write_parquet(snakemake.output[0])