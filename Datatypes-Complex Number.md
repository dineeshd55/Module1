# 🧮 Datatypes-Complex Number Creation in Python

Name: Dineeesh A

Reg No: 26015651

## 🎯 Aim
To write a Python program that reads two integers, creates a complex number using them, and then prints the complex number along with its real and imaginary parts.

## 🧠 Algorithm
1. Read an integer input from the user and assign it to the variable `a` (real part).
2. Read another integer input from the user and assign it to the variable `b` (imaginary part).
3. Create a complex number `x` using the `complex(a, b)` function.
4. Print the complex number `x`.
5. Print the real part of `x` using `x.real`.
6. Print the imaginary part of `x` using `x.imag`.

## Explanation
A complex number has a real part and an imaginary part. The `complex(real, imag)` function creates one, and Python writes its imaginary component with the suffix `j`. The `.real` and `.imag` attributes return the two components as floating-point values.

## 💻 Program
```python
a = int(input("Enter the real part (integer): "))
b = int(input("Enter the imaginary part (integer): "))

x = complex(a, b)

print("Complex number:", x)
print("Real part:", x.real)
print("Imaginary part:", x.imag)
```

## Output
For inputs `-4` and `7`:
```text
Enter the real part (integer): -4
Enter the imaginary part (integer): 7
Complex number: (-4+7j)
Real part: -4.0
Imaginary part: 7.0
```

## Result
The program constructs and displays the complex number and each of its components.
