def printl(n):
    if n <=0:
      return
    print("Code")
    printl(n // 2)
    printl(n // 2)

printl(8)