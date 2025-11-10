library(ggplot2)
library(readr)

custos <- read_csv("custos.csv")
receitas <- read_csv("receitas.csv")

# Gráfico de custos por categoria
ggplot(custos, aes(x=categoria, y=valor, fill=categoria)) +
  geom_bar(stat="summary", fun="sum") +
  labs(title="Custos por Categoria", x="Categoria", y="Valor (R$)")

# Evolução das receitas
ggplot(receitas, aes(x=as.Date(data), y=valor)) +
  geom_line(color="darkgreen", size=1.2) +
  labs(title="Evolução das Receitas", x="Data", y="Valor (R$)")