# def divide(a,b):
#     try:
#         print("program is starting")
#         result = a/b
#         print("the result is,", result)
#     except ZeroDivisionError:
#         print("you can not make zero devision")
#     print("program is finished")
#
# divide(10, 4)
# divide(5, 0)
from unittest import result






# def readposint():
#     while True:
#         text = input("please enter a positive integer: ")
#         try:
#             n = int(text)
#             if n>0:
#                 return n
#             else:
#                 print(n, "is not a positive integer, try again!")
#         except ValueError:
#             print(text, "is not a integer, try again!")
#
# number=readposint()
# print(number)





#
# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "wrong statement"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "unknown operator"
#     except ValueError:
#         return "not a number"
#     except ZeroDivisionError:
#         return ("you can not division by zero")
#     return result
#
# while True:
#     text = input("operation (to quit press q)")
#     if text == "q":
#         break
#     print(calculate(text))




#
# def process(data,index):
#     try:
#         value=data[index]
#         result= 100/value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("you cant divide by zero")
#     else:
#         print("result is ",result)
#     finally:
#         print("the process is done")
#
# nums = [4,0,5]
# process(nums,0)
# process(nums,1)
# process(nums,7)





#
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def totalcost(prices, cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total += prices[item] * quantity
#         except ValueError:
#             print("Invalid cart item")
#         except KeyError:
#             print("the key is not found")
#     return total
#
# print("totalcost is ", totalcost(prices, cart))



