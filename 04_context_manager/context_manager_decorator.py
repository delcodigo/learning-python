import time
from contextlib import contextmanager

@contextmanager
def timer():
  start_time = time.time() * 1000
  try:
    yield
  finally:
    print(f"The time ellapsed is: {(time.time() * 1000) - start_time}")

with timer():
  time.sleep(2)