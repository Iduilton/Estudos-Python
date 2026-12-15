# Cabeçalho
print("=" * 50)
print("RELATÓRIO DE PRODUÇÃO".center(50))
print("=" * 50)

# Identificação
print("Data: ", end="")
print(14, 12, 2026, sep="/")

print("Unidade: ", end="")
print("Fábrica de Papel\n")

# Cabeçalho da tabela
print(
    "Turno\t".expandtabs(12),
    "Produção\t".expandtabs(12),
    "Meta\t".expandtabs(12),
    "Situação",
    sep="",
)

print("-" * 50)

# Turno da madrugada
print("Madrugada\t".expandtabs(12), end="")
print("350 t\t".expandtabs(12), end="")
print("340 t\t".expandtabs(12), end="")
print("Atingida")

# Turno da manhã
print("Manhã\t".expandtabs(12), end="")
print("320 t\t".expandtabs(12), end="")
print("340 t\t".expandtabs(12), end="")
print("Não atingida")

# Turno da tarde
print("Tarde\t".expandtabs(12), end="")
print("345 t\t".expandtabs(12), end="")
print("340 t\t".expandtabs(12), end="")
print("Atingida")

print("-" * 50)

# Resumo da produção
print("Produção total:".ljust(16), "1015 t", sep="")
print("Meta diária:".ljust(16), "1020 t", sep="")
print("Situação:".ljust(16), "Meta não atingida", sep="")

# Rodapé
print("=" * 50)
