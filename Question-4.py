a = int(input("Enter the real part (integer): "))
b = int(input("Enter the imaginary part (integer): "))

x = complex(a, b)

print("Complex number:", x)
print("Real part:", x.real)
print("Imaginary part:", x.imag)