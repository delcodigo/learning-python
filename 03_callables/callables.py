def calla_all(*args):
  func_list = args

  def call_them_all(*args, **kwargs):
    return tuple(func(*args, **kwargs) for func in func_list)

  return call_them_all

def signal_a(name):
  print(f"Calling signal A to {name}")
  return "signal called successfully"

def register_b(name):
  print(f"Registrying user {name}")
  return "User registered succesfully"

all_the_signs = calla_all(signal_a, register_b)
print(all_the_signs("Camilo"))