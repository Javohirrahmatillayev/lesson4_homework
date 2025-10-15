# 1 - TOPSHIRIQ ITERATOR ORQALI FIBONACCI SONLARINI HISOBLASH

# class FibonacciNumbers:
#     def __init__(self, n):
#         self.n = n
#         self.i = 0
#         self.a = 0
#         self.b = 1
        
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.i >= self.n:
#             raise StopIteration
#         if self.i == 0:
#             self.i += 1
#             return 0
#         elif self.i == 1:
#             self.i += 1
#             return 1
#         else:
#             next_value = self.a + self.b
#             self.a, self.b = self.b, next_value 
#             self.i += 1
#             return self.b  

# number = int(input("Enter number: "))

# for num in FibonacciNumbers(number):
#     print(num, end=" ")


# 2- TOPSHIRIQ GENERATOR ORQALI 

# def fibonacci_numbers(n):
#     a, b = 0, 1 
#     for _ in range(n):
#         yield a
#         a,b = b, a+b
        
# number = int(input("Enter number: "))
        
# for num in fibonacci_numbers(number):
#     print(num, end=" ")



    
    