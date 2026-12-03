from functools import wraps
import time
from itertools import count
import random

#ამოცანა 1
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b if b != 0 else 'Cannot divide on 0'
operations = {'add': add, 'sub':sub,'mul':mul,'div':div}

num1 = float(input('Please enter first number: '))
num2 = float(input('Please enter second number: '))
operation = input('Please select an operation(add, sub, mul, div): ').strip().lower()

if operation in operations:
    selected_func = operations[operation]
    result = selected_func(num1,num2)
    print(f'Result: {result}')
else:
    print('Wrong operation given')

#ამოცანა 2.1

def greet(func):
    def wrapper(*args,**kwargs):
        print('Starting....')
        result1 = func(*args,**kwargs)
        print('Done!')
        return result1
    return wrapper

@greet
def addition(a,b):
    print(a+b)
    return a+b
addition(3,4)
#ამოცანა 2.2

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.perf_counter()
        time_fun = func(*args,**kwargs)
        end = time.perf_counter() - start
        print(f"{func.__name__} took {end:.6f} seconds")
        return time_fun
    return wrapper
@timer
def bigLoop(a):
    count1 = 0
    for i in range(a):
        print(count1)
        count1 += 1
    return count1
bigLoop(10000000)
#ამოცანა 3.1
def min_age(limit):
    @wraps(limit)
    def wrapper(age,*args,**kwargs):
        if int(age) < 18:
            print('Access denied')
        else:
            print('Welcome!')
        return limit(age,*args,**kwargs)
    return wrapper

@min_age
def enter_club(age):
    return age

enter_club(20)
enter_club(16)
# ამოცანა 3.2
def retry(times):
  def decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
      for _ in range(times):
        try:
          return func(*args, **kwargs)
        except Exception:
          pass
      print("All attempts failed")

    return wrapper

  return decorator


@retry(5)
def random_division():
  number = random.randint(0,3)
  print(f"Dividing 10 by {number}")
  resul1= 10 / number
  print(f"Result: {resul1}")


random_division()