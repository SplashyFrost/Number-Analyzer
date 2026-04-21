print("=== Number Analyzer ===")
list = []

def somma(list):
    s = 0
    for i in list:            #sum of value
        s += i
    return s

def massimo(list):
       max_val = None
       for i in list:
           if max_val is None or i > max_val:              #max value
              max_val = i
       return max_val

def conta_positivi(list):
    count = 0
    for i in list:
        if i > 0:
          count += 1              #positive numbers
    return count

def media(list):
    som = 0
    co = 0
    for i in list:
        som += i
        co += 1                  #average numbers
    if co == 0:
        return 0
    return som / co

while True:
    x = input("give me a number (digit stop for exit): ").lower().strip()
    if x == "stop":
       print()
       print("=== Results ===")
       print("sum: ", somma(list))
       print("maximum value: ", massimo(list))
       print("positive number: ", conta_positivi(list))        #style
       print("average of numbers: ", media(list))
       break
    try:
       nu = int(x)
       list.append(nu)
    except ValueError:
              print("its not a command or number")
