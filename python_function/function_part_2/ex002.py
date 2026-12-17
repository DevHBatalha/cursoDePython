"""Explore local scope with a nested function.

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex002.py
"""

#Escopo da função

def myfunc():
  """Demonstrate access to an enclosing function's local variable.
  """
  x = 300
  def myinnerfunc():
    """Print the value from the enclosing scope.
    """
    print(x)
  myinnerfunc()

myfunc()