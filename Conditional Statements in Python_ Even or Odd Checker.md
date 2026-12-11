# Conditional Statements in Python: Even or Odd Checker

## 🎯 Aim
To write a Python program to check whether the given number is **even** or **odd** using `if...else` statements.

## 🧠 Algorithm
1. Get an input from the user.
2. Convert the input to an integer and store it in a variable `a`.
3. Use the modulo operator `%` to check if `a % 2 == 0`.
   - If true, print `"EVEN"`.
   - Else, print `"ODD"`.
4. End the program.

## 🧾 Program

Name: Dineeesh A

Reg No: 26015651

```python
a = int(input("Enter an integer: "))

if a % 2 == 0:
    print("EVEN")
else:
    print("ODD")
```
## Output
For an input of `8`:
```text
Enter an integer: 8
EVEN
```

For an input of `-3`:
```text
Enter an integer: -3
ODD
```
## Result
The program correctly identifies positive and negative integers as even or odd.
