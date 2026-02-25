# file1.py

def function_from_file1():
    print("Function from file1")

def call_file2_function():
    from file2 import function_from_file2   # 🔥 Import inside function
    function_from_file2()
