import polars as pl
import matplotlib

matplotlib.use("Agg")
from plotnine import ggplot, aes, geom_point, labs

df = pl.read_parquet(snakemake.input[0])
p_sepal = (
    ggplot(df, aes("sepal_length", "sepal_width", color="species"))
    + geom_point()
    + labs(title="Sepal Length vs Sepal Width")
)
p_sepal.save(snakemake.output.sepal, dpi=200)
p_petal = (
    ggplot(df, aes("petal_length", "petal_width", color="species"))
    + geom_point()
    + labs(title="Petal Length vs Petal Width")
)
p_petal.save(snakemake.output.petal, dpi=200)