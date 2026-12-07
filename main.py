def main() -> None:
 """UST Trainee Project --  Sprint 1 build"""
 print("UST Trainee Project started. Welcome!")
 greet()
 farewell()
 batch = get_batch_info()
if __name__ == '__main__':
 main()

def greet():
 print("Hello")

def farewell():
 print("Byee")

def  get_batch_info():
 batch = {
  "batch_name": "MCA",
  "trainee_count" : 6,
  "start_date" : "10-12-2026"
 }
 return batch

def summary():
 print("summary")