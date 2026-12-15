##(Fibonacci Number - LC 509)
def fib(n):
    if n==0:
        return 0
    if n ==1:
        return 1
    return fib(n-1)+fib(n-2) #phele left side solve hugi phir right side

print(fib(3))