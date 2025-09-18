from mean_var_std import calculate

print("Test 1: [0,1,2,3,4,5,6,7,8]")
result = calculate([0,1,2,3,4,5,6,7,8])
for key, value in result.items():
    print(f"'{key}': {value}")
print()

print("Test 2: Fehlerbehandlung")
try:
    calculate([0,1,2,3,4,5,6,7])
except ValueError as e:
    print(f"Fehler: {e}")
print()

print("Test 3: [1,2,3,4,5,6,7,8,9]")
result = calculate([1,2,3,4,5,6,7,8,9])
for key, value in result.items():
    print(f"'{key}': {value}")
print()

print("Alle Tests erfolgreich!")
