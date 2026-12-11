
# Ex 1:Datatypes-Boolean Expression Evaluation in Python

Name: Dineeesh A

Reg No: 26015651

## 🎯 Aim
To write a Python program that evaluates and prints the results of boolean and arithmetic expressions involving `True` and `False`.

## 🧠 Algorithm
1. Set variable `a` to the result of the expression `0 == True`.
2. Set variable `b` to the result of the expression `False == False`.
3. Set variable `c` to the result of the expression `True + True`.
4. Set variable `d` to the result of the expression `False + 9`.
5. Print the value of `a` with the label "a is".
6. Print the value of `b` with the label "b is".
7. Print the value of `c` with the label "c:".
8. Print the value of `d` with the label "d:".

## Explanation
`True` and `False` are Python's Boolean values, and `==` checks whether two values are equal. In Python, `True` behaves like `1` and `False` like `0` in arithmetic, so adding them produces integer results.

## 💻 Program
```python
a = (0 == True)
b = (False == False)
c = True + True
d = False + 9

print("a is", a)
print("b is", b)
print("c:", c)
print("d:", d)
```

## Output
```text
a is False
b is True
c: 2
d: 9
```

## Result
The expressions evaluate to `False`, `True`, `2`, and `9`, respectively.
