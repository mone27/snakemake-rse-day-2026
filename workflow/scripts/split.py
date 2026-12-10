import polars as pl

df = pl.read_parquet(snakemake.input[0])
df.filter(pl.col("species") == snakemake.wildcards.species).write_parquet(snakemake.output[0])