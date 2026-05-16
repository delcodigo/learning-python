import time

class Timer:
  def __enter__(self):
    self.time = time.time() * 1000

  def __exit__(self, exc_type, exc, tb):
    print(f"The time ellapsed is: {(time.time() * 1000) - self.time}")

with Timer():
  time.sleep(2)