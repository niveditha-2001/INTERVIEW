# import unittest
# import os
# class TestLogErrorExtraction(unittest.TestCase):
#     def setUp(self):
#         # Create sample log file before each test
#         with open("app1.log", "w") as f:
#             f.write("INFO: Application started\n")
#             f.write("INFO: Connecting to database\n")
#             f.write("ERROR: Database connection failed\n")
#             f.write("WARNING: Low memory\n")
#             f.write("Error: Invalid user input\n")
#             f.write("INFO: Application stopped\n")
#         # Run the function
#         with open("app1.log", "r") as log, open("error.log", "w") as err:
#             for line in log:
#                 if "error" in line.lower():
#                     err.write(line)
#     def test_error_file_created(self):
#         self.assertTrue(os.path.exists("error.log"))
#     def test_error_line_count(self):
#         with open("error.log", "r") as f:
#             lines = f.readlines()
#         self.assertEqual(len(lines), 2)

#     def test_correct_error_content(self):
#         with open("error.log", "r") as f:
#             content = f.read()
#         self.assertIn("ERROR: Database connection failed", content)
#         self.assertIn("Error: Invalid user input", content)
#     def test_no_info_lines_present(self):
#         with open("error.log", "r") as f:
#             content = f.read()
#         self.assertNotIn("INFO", content)
#     def tearDown(self):
#         # Clean up files after each test
#         os.remove("app1.log")
#         os.remove("error.log")
# if __name__ == "__main__":
#     unittest.main()


# with open("app1.log", "w") as f:
#     f.write("INFO: Application started\n")
#     f.write("INFO: Connecting to database\n")
#     f.write("ERROR: Database connection failed\n")
#     f.write("WARNING: Low memory\n")
#     f.write("Error: Invalid user input\n")
#     f.write("INFO: Application stopped\n")
# error_count=0
# with open("app1.log", "r") as log, open("error.log", "w") as err:
#     for line in log:
#         if "error" in line.lower():
#             err.write(line)
#             error_count+=1
# print("Total error lines",error_count)

# # using count for count we need to read once again
# with open("app1.log", "r") as log:
#     content = log.read().lower()
#     error_count = content.count("error")
# print("Total error lines:", error_count)

# def add(a, b):
#     return a + b
#
# if __name__ == "__main__":
#     print("This is file1")

# x = 0
# while x < 100:
#     x += 2
# print(x)

# for num in range(10, 14):
#    for i in range(2, num):
#          if num%i == 1:
#               print(num)
#               break

# var = 10
# for i in range(10):
#     for j in range(2,10,1):
#         if var % 2 == 0:
#             continue
#         else:
#             var += 1
# print(var)

# def sam(a,b):
#     a=a+b
#     b=a-b
#     a=a-b
#     return a,b
# print(sam(10,20))

# with open("app1.log", "w") as f:
#     f.write("INFO: Application started\n")
#     f.write("INFO: Connecting to database\n")
#     f.write("ERROR: Database connection failed\n")
#     f.write("WARNING: Low memory\n")
#     f.write("Error: Invalid user input\n")
#     f.write("INFO: Application stopped\n")
#     # Run the function
# with open("app1.log", "r") as log, open("error.log", "w") as err:
#     for line in log:
#         if "error" in line.lower():
#             err.write(line)

with open("app1.log", "w") as v:
    v.write("INFO: Application started\n")
    v.write("INFO: Connecting to database\n")
    v.write("ERROR: Database connection failed\n")
    v.write("WARNING: Low memory\n")
    v.write("Error: Invalid user i  nput\n")
    v.write("INFO: Application stopped\n")
with open("app1.log",'r') as var1, open("error.log",'w') as var2:
    for line in var1:
        if 'error' in line.lower():
            var2.write(line)




