from ctypes import py_object
import ctypes
a = "hello"
b = "hello"

print("address a : ",id(a))
print("address b : ",id(b))

a += "world"

print("address after change")
print("address a : ",id(a))
print("address b : ",id(b))

c = "hello"
print(id(c))

print(f"value at address {id(a)} is : {ctypes.cast(id(a),py_object).value}")