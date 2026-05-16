from functools import wraps

def memoize(func):
  cache = {}
  @wraps(func)
  def wrapper(*args, **kwargs):
    key = (args, tuple(sorted(kwargs.items())))
    if key in cache:
      return cache[key]
    
    result = func(*args, **kwargs)
    cache[key] = result

    return result
  
  return wrapper

@memoize
def factorial(n):
  return n * factorial(n - 1) if n else 1

print(f"factorial(10)={factorial(10)}")
print(f"factorial(5)={factorial(5)}")
print(f"factorial(12)={factorial(12)}")