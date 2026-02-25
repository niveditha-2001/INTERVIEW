# file2.py

def function_from_file2():
    print("Function from file2")

def call_file1_function():
    from file1 import function_from_file1   # 🔥 Import inside function
    function_from_file1()
