# def list_sum(a, b):
#   list3=[]
#   list3.extend(list1)
#   list3.extend(list2)
#   return list3
#
# list1 = [1, 2, 3, 4]
# list2 = ["Red", "Green", "Black"]
# print(list_sum(list1, list2))
from encodings import normalize_encoding


########### EXAMPLE 2 ############

# def common_elements(list1, list2):
#   for elem in list1:
#       if elem in list2:
#           print(elem)
#
#
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
# common_elements(list_a, list_b)

#
# def check_palindromn(a_list):
#     reversed_list =[]
#     for elem in a_list:
#         reversed_list.insert(0,elem)
#     if a_list == reversed_list:
#         print("Palindrom")
#     else:
#         print("Not Palindrom")
#
# a = [1,2,3,2,1]
# b =[4,5,6]
# check_palindromn(a)
# check_palindromn(b)
#
# def second_largest(lst):
#     largest = max(lst)
#     second = None
#     for elem in lst:
#         if elem!= largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
# list= [10, 3, 8, 10, 2]
# print(second_largest(list))
import random
from unittest import result


# def filter_range(lst):
#     result = []
#     for i in lst:
#         if 10<= i <=50:
#             result.append(i)
#     return result
#
# a = [5,15,10,25,50,51,33,8]
# print(filter_range(a))

# def interleaveStrings(s1, s2):
#     result = []
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleaveStrings("123", "DOG"))
#
# def factorial(n):
#     m = 1
#     for i in range(1, n+1):
#         m *= i
#     return m
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#         return n == total
#
# print(isStrong(145))
#
# passed = 0
# total = 0
# failed = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed += 1
#     else:
#         failed += 1
#     total  = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: " , passed)
# print("Failed: " , failed)
# if count == 0:
#     print("no score entered.")
# else:
#     print("Average" , total / count)

# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)
