# Python Learning Lab

> A practical collection of Python exercises by Hélio Domingos Tavares Batalha.

![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)
![Python files](https://img.shields.io/badge/Python_files-93-green)
![Focus](https://img.shields.io/badge/Focus-Practice-orange)

## About

This repository records my progress in Python, from basic input and arithmetic to functions, collections and interactive programs. Run each exercise with its supporting modules in the original folder structure. The code uses the Python standard library.

The index and module summaries are in English. Some original docstrings, prompts and program messages remain in Portuguese.

## Getting started

1. Install Python 3.
2. Clone the repository and open its folder in VS Code.
3. Run an exercise from the repository root.

   ```bash
   git clone https://github.com/DevHBatalha/cursoDePython.git
   cd cursoDePython
   python python_function/function_part_2/ex008.py
   ```

In PyHELP, enter a name such as `math`, `list` or `print` to read its documentation. Enter `FIM` to exit. If your system uses `python3`, substitute it for `python`.

## Learning topics

- [Introduction](#introduction) · 5 exercises
- [Primitive types](#primitive-types) · 2 exercises
- [Operators](#operators) · 9 exercises
- [Conditionals](#conditionals) · 7 exercises
- [Nested conditionals](#nested-conditionals) · 4 exercises
- [For loops](#for-loops) · 7 exercises
- [While loops](#while-loops) · 4 exercises
- [Lists](#lists) · 7 exercises
- [Nested lists and matrices](#nested-lists-and-matrices) · 6 exercises
- [Tuples](#tuples) · 9 exercises
- [Dictionaries](#dictionaries) · 5 exercises
- [Standard library modules](#standard-library-modules) · 3 exercises
- [Functions](#functions) · 4 exercises
- [Function arguments and documentation](#function-arguments-and-documentation) · 9 exercises

- [Error handling](#error-handling) — 2 examples
- [Modules and packages](#modules-and-packages) — import and reuse functions

## Exercise index

Expand a topic to view its exercises and learning goals.

### Introduction

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex001.py`](./python_intro/ex001.py) | Print a greeting to the terminal. |
| [`ex002.py`](./python_intro/ex002.py) | Read a name and display a personalized greeting. |
| [`python_input.py`](./python_intro/python_input.py) | Read a name, age and weight using input conversions. |
| [`python_intro.py`](./python_intro/python_intro.py) | Print a first Python greeting. |
| [`python_sintax.py`](./python_intro/python_sintax.py) | Practice variables and formatted strings with personal details. |

</details>

### Primitive types

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex001.py`](./types_primitives/ex001.py) | Read two integers and display their sum. |
| [`ex002.py`](./types_primitives/ex002.py) | Inspect a string using character and case checks. |

</details>

### Operators

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex001.py`](./python_operators/ex001.py) | Calculate the predecessor and successor of an integer. |
| [`ex002.py`](./python_operators/ex002.py) | Calculate the double, triple and square root of a number. |
| [`ex003.py`](./python_operators/ex003.py) | Calculate the mean of three grades. |
| [`ex004.py`](./python_operators/ex004.py) | Apply a five percent discount to a product price. |
| [`ex005.py`](./python_operators/ex005.py) | Calculate a salary after a fifteen percent increase. |
| [`ex006.py`](./python_operators/ex006.py) | Convert Celsius to Fahrenheit. |
| [`medidas.py`](./python_operators/medidas.py) | Convert metres to centimetres and millimetres. |
| [`operators.py`](./python_operators/operators.py) | Demonstrate arithmetic operations on two integers. |
| [`tabuada.py`](./python_operators/tabuada.py) | Print the multiplication table for a chosen integer. |

</details>

### Conditionals

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex001.py`](./python_condicionais/ex001.py) | Compare a name with a target using if and else. |
| [`ex002.py`](./python_condicionais/ex002.py) | Calculate the mean of two grades and check the threshold. |
| [`ex003.py`](./python_condicionais/ex003.py) | Compare a guess with a randomly selected number. |
| [`ex004.py`](./python_condicionais/ex004.py) | Calculate a sample fine for speed above a threshold. |
| [`ex005.py`](./python_condicionais/ex005.py) | Check whether an integer is even or odd. |
| [`ex006.py`](./python_condicionais/ex006.py) | Check whether a year is a leap year. |
| [`ex007.py`](./python_condicionais/ex007.py) | Find the smallest and largest of three integers. |

</details>

### Nested conditionals

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex001.py`](./python_condicionais/condicoes_aninhadas/ex001.py) | Compare a sample monthly loan payment with an income threshold. |
| [`ex002.py`](./python_condicionais/condicoes_aninhadas/ex002.py) | Convert an integer to binary, octal or hexadecimal. |
| [`ex003.py`](./python_condicionais/condicoes_aninhadas/ex003.py) | Compare two integers and handle equality. |
| [`ex004.py`](./python_condicionais/condicoes_aninhadas/ex004.py) | Calculate the time before or after a sample registration age. |

</details>

### For loops

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./python_repeticao/repFor/ex00.py) | Print a sequence of integers with range(). |
| [`ex001.py`](./python_repeticao/repFor/ex001.py) | Print integers from one to a chosen number using range(). |
| [`ex002.py`](./python_repeticao/repFor/ex002.py) | Count through a user-defined range with a chosen step. |
| [`ex003.py`](./python_repeticao/repFor/ex003.py) | Display a countdown with a short pause. |
| [`ex004.py`](./python_repeticao/repFor/ex004.py) | Print the even integers from 2 to 50. |
| [`ex005.py`](./python_repeticao/repFor/ex005.py) | Sum and count odd multiples of three up to 500. |
| [`ex006.py`](./python_repeticao/repFor/ex006.py) | Display divisibility checks for a positive integer. |

</details>

### While loops

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./python_repeticao/repWhile/ex00.py) | Print a sequence using a while loop. |
| [`ex001.py`](./python_repeticao/repWhile/ex001.py) | Repeat number input until the user chooses to stop. |
| [`ex002.py`](./python_repeticao/repWhile/ex002.py) | Validate a choice using a while loop. |
| [`ex003.py`](./python_repeticao/repWhile/ex003.py) | Run a menu for arithmetic and comparison operations. |

</details>

### Lists

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./variaveis_compostas/python_list/ex00.py) | Collect numbers and display them in descending order. |
| [`ex0001.py`](./variaveis_compostas/python_list/ex0001.py) | Collect five integers and report the positions of their minimum and maximum. |
| [`ex001.py`](./variaveis_compostas/python_list/ex001.py) | Find the length of a list. |
| [`ex002.py`](./variaveis_compostas/python_list/ex002.py) | Collect five integers and find their minimum and maximum. |
| [`ex003.py`](./variaveis_compostas/python_list/ex003.py) | Collect unique numbers and sort them in ascending order. |
| [`ex004.py`](./variaveis_compostas/python_list/ex004.py) | Insert five numbers in sorted order without calling sort(). |
| [`ex005.py`](./variaveis_compostas/python_list/ex005.py) | Remove an item from a list. |

</details>

### Nested lists and matrices

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./variaveis_compostas/python_list/lista_composta/ex00.py) | Display names and ages stored in a nested list. |
| [`ex001.py`](./variaveis_compostas/python_list/lista_composta/ex001.py) | Collect three people and classify them by age. |
| [`ex002.py`](./variaveis_compostas/python_list/lista_composta/ex002.py) | Separate input numbers into sorted even and odd lists. |
| [`ex003.py`](./variaveis_compostas/python_list/lista_composta/ex003.py) | Populate and display a three-by-three matrix. |
| [`ex004.py`](./variaveis_compostas/python_list/lista_composta/ex004.py) | Sum even matrix values and the third column, and find the maximum in the second row. |
| [`media.py`](./variaveis_compostas/python_list/lista_composta/media.py) | Calculate the mean of values in a list. |

</details>

### Tuples

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./variaveis_compostas/python_tuples/ex00.py) | Access tuple elements with indexes and slices. |
| [`ex001.py`](./variaveis_compostas/python_tuples/ex001.py) | Iterate over a tuple of fruits. |
| [`ex002.py`](./variaveis_compostas/python_tuples/ex002.py) | Iterate over tuples with indexes and enumerate(). |
| [`ex003.py`](./variaveis_compostas/python_tuples/ex003.py) | Sort the contents of a tuple into a new list. |
| [`ex004.py`](./variaveis_compostas/python_tuples/ex004.py) | Map an integer from zero to twenty to its written name. |
| [`ex005.py`](./variaveis_compostas/python_tuples/ex005.py) | Slice and sort a tuple of football club names. |
| [`ex006.py`](./variaveis_compostas/python_tuples/ex006.py) | Generate random numbers and find their minimum and maximum. |
| [`ex007.py`](./variaveis_compostas/python_tuples/ex007.py) | Count occurrences, locate a value and filter even numbers. |
| [`ex008.py`](./variaveis_compostas/python_tuples/ex008.py) | Display alternating product names and prices as a table. |

</details>

### Dictionaries

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./variaveis_compostas/python_dit/ex00.py) | Create, update and remove dictionary entries. |
| [`ex000.py`](./variaveis_compostas/python_dit/ex000.py) | Access and inspect a dictionary of manager email addresses. |
| [`ex001.py`](./variaveis_compostas/python_dit/ex001.py) | Store a student grade and determine a status. |
| [`ex002.py`](./variaveis_compostas/python_dit/ex002.py) | Roll dice for four players and rank their scores. |
| [`ex003.py`](./variaveis_compostas/python_dit/ex003.py) | Collect employment details and estimate retirement age using a sample rule. |

</details>

### Standard library modules

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex001.py`](./modulos/ex001.py) | Calculate a square root with math.sqrt(). |
| [`ex002.py`](./modulos/ex002.py) | Round a number up with math.ceil(). |
| [`ex003.py`](./modulos/ex003.py) | Calculate sine, cosine and tangent using radians. |

</details>

### Functions

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./python_function/ex00.py) | Define and call a first function. |
| [`ex001.py`](./python_function/ex001.py) | Calculate a rectangular area with function arguments. |
| [`ex002.py`](./python_function/ex002.py) | Print formatted messages with a reusable function. |
| [`ex003.py`](./python_function/ex003.py) | Count up or down with a configurable step. |

</details>

### Function arguments and documentation

<details>
<summary>View exercises</summary>

| File | Learning goal |
| --- | --- |
| [`ex00.py`](./python_function/function_part_2/ex00.py) | Inspect a counting function's docstring with help(). |
| [`ex001.py`](./python_function/function_part_2/ex001.py) | Return a Boolean indicating whether a number is even. |
| [`ex002.py`](./python_function/function_part_2/ex002.py) | Explore local scope with a nested function. |
| [`ex003.py`](./python_function/function_part_2/ex003.py) | Return the factorial of a number. |
| [`ex004.py`](./python_function/function_part_2/ex004.py) | Return a voting status based on a calculated age. |
| [`ex005.py`](./python_function/function_part_2/ex005.py) | Calculate a factorial with an optional display argument. |
| [`ex006.py`](./python_function/function_part_2/ex006.py) | Use default arguments for a football player profile. |
| [`ex007.py`](./python_function/function_part_2/ex007.py) | Summarize multiple grades using variadic arguments and a dictionary. |
| [`ex008.py`](./python_function/function_part_2/ex008.py) | Run PyHELP, an interactive interface to Python's help() function. |

</details>

### Error handling

<details>
<summary>View examples</summary>

| File | Learning goal |
| --- | --- |
| [ex00.py](./python_errors/ex00.py) | Handle invalid input, division by zero and interruption with try, except, else and finally. |
| [ex001.py](./python_errors/ex001.py) | Explore retrying integer conversion with a reusable input function. |

</details>

### Modules and packages

<details>
<summary>View examples</summary>

| File | Learning goal |
| --- | --- |
| [ex00.py](./python_modulos/ex00.py) | Import the local utilities module and calculate a factorial. |
| [uteis.py](./python_modulos/uteis.py) | Define reusable calculation functions. |
| [ex001/teste.py](./python_modulos/ex001/teste.py) | Import currency functions from a subdirectory. |
| [ex001/moeda.py](./python_modulos/ex001/moeda.py) | Define price adjustments, doubling and halving. |
| [ex002/teste.py](./python_modulos/ex002/teste.py) | Use a module in the same folder and format monetary values. |
| [ex002/moeda.py](./python_modulos/ex002/moeda.py) | Implement calculations and currency formatting. |
| [ex003/teste.py](./python_modulos/ex003/teste.py) | Import the currency module from the utilidadescev package. |
| [utilidadescev/moeda](./python_modulos/ex003/utilidadescev/moeda/__init__.py) | Group currency functions and a formatted summary in a package. |
| [utilidadescev/dado](./python_modulos/ex003/utilidadescev/dado/__init__.py) | Explore a separate package for dice utilities. |

Run these examples from the repository root:

~~~bash
python python_modulos/ex001/teste.py
python python_modulos/ex002/teste.py
python python_modulos/ex003/teste.py
python python_errors/ex00.py
~~~

</details>

## Notes

These are learning exercises. Some use simplified rules and sample thresholds for practice. Review the source and try different inputs when exploring each example.

## Author

Hélio Domingos Tavares Batalha · [GitHub](https://github.com/DevHBatalha)
