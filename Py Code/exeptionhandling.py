# a=26
# b=13
# try:
#     print(a/b)
# except (ZeroDivisionError,TypeError):
#     print("Division by zero")
# else:
#     print('not error')
# finally:
#     print('finally')
# 1.
#  Write a program to divide two numbers and handle divide-by-zero error.
# a=10
# b=0
# try:
#     print(a/b)
# except ZeroDivisionError:
#     print("Division by zero")
# 2.
# Take integer input from user and handle invalid input.
# try:
#     a=int(input())
#     print(a)
# except:
#     print("not int input")
# 3.
# Access invalid list index and handle exception.
# try:
#     l=[1,2,3]
#     print(l[1])
#     print(l[11])
# except IndexError:
#     print("IndexError")
# 4.
#
# Access missing dictionary key safely.
# d={1:2,'a':'b',22:99}
# try:
#     print(d[1])
#     print(d[20])
# except KeyError:
#     print("IndexError")
# 5.
#
# Convert "abc" to integer and handle error.
# a='abs'
# try:
#     a=int(a)
#     print(a)
# except ValueError:
#     print('a is not a number')
# 6.
# Import non-existing module and handle exception.
# try:
#     import dj
# except ImportError:
#     print('dj is not module')
# 7.
# Open missing file and handle error.
# try:
#     file=open("file.txt","r")
# except FileNotFoundError:
#     print("File not found")
# # 8.
# Add string + integer and handle exception.
# a=10
# b='a'
# try:
#     print(a+b)
# except :
#     print(" went wrong." )
# 9.
#
# Create a program to safely print tuple index.

# 10
#
# Take user age input and handle wrong datatype.
# try:
#     a=int(input("Enter a number:"))
#     if a>0:
#         print(a)
# except:
#     print("Invalid input")

#default xcept block
# Example 1
# try:
#     a = 10
#     b = 0
#     print(a / b)
#
# except:
#     print("Some error occurred")
#
# # Example 2
# try:
#     x = int("hello")
#
# except:
#     print("Invalid conversion")
#
# # Example 3
# try:
#     l = [1, 2, 3]
#     print(l[10])
#
# except:
#     print("Index problem")
#
# # Example 4
# try:
#     d = {"name": "Ram"}
#     print(d["age"])
#
# except:
#     print("Key not found")
#
# # Example 5
# try:
#     import abcxyz
#
# except:
#     print("Module not found")
#
# # specific except block
# # Example 1
# try:
#     print(10 / 0)
#
# except ZeroDivisionError:
#     print("Cannot divide by zero")
#
#
# # Example 2
# try:
#     x = int("abc")
#
# except ValueError:
#     print("Invalid integer value")
#
# # Example 3
# try:
#     l = [1, 2]
#     print(l[5])
#
# except IndexError:
#     print("Index out of range")
#
# # Example 4
# try:
#     d = {"a": 1}
#     print(d["b"])
#
# except KeyError:
#     print("Key does not exist")
#
# # Example 5
# try:
#     f = open("demo.txt")
#
# except FileNotFoundError:
#     print("File not found")
#
# #generic except block
# # Example 1
# try:
#     print(10 / 0)
#
# except Exception as e:
#     print("Error:", e)
#
# # Example 2
# try:
#     x = int("python")
#
# except Exception as e:
#     print("Error:", e)
#
# # Example 3
# try:
#     l = [1, 2]
#     print(l[10])
#
# except Exception as e:
#     print("Error:", e)
#
#
# # Example 4
# try:
#     d = {"name": "Om"}
#     print(d["age"])
#
# except Exception as e:
#     print("Error:", e)
#
#
# # Example 5
# try:
#     import wrongmodule
#
# except Exception as e:
#     print("Error:", e)
#
#
# #multiple except block
# # Example 1
# try:
#     a = int(input("Enter number: "))
#     print(10 / a)
#
# except ValueError:
#     print("Enter only numbers")
#
# except ZeroDivisionError:
#     print("Division by zero not allowed")
#
#
# # Example 2
# try:
#     l = [1, 2, 3]
#     print(l[5])
#
# except ValueError:
#     print("Value Error")
#
# except IndexError:
#     print("Index Error")
#
# # Example 3
# try:
#     d = {"a": 1}
#     print(d["b"])
#
# except KeyError:
#     print("Wrong key")
#
# except Exception:
#     print("Other error")
#
# # Example 4
# try:
#     x = int("abc")
#     print(10 / x)
#
# except ValueError:
#     print("Conversion error")
#
# except ZeroDivisionError:
#     print("Zero division error")
#
# # Example 5
# try:
#     f = open("sample.txt")
#     print(10 / 0)
#
# except FileNotFoundError:
#     print("File missing")
#
# except ZeroDivisionError:
#     print("Cannot divide by zero")
