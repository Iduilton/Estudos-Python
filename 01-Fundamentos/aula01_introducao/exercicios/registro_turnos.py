# Cabeçalho
print("=" * 40)
print("HORÁRIO DOS TURNOS".center(40))
print("=" * 40)

# Turno da madrugada
print("Madrugada:".ljust(11), end="")
print("23", "55", sep=":", end=" - ")
print("07", "00", sep=":")

# Turno da manhã
print("Manhã:".ljust(11), end="")
print("06", "45", sep=":", end=" - ")
print("15", "45", sep=":")

# Turno da tarde
print("Tarde:".ljust(11), end="")
print("15", "30", sep=":", end=" - ")
print("00", "11", sep=":")

print("=" * 40)

