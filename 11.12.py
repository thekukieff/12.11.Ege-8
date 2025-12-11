from itertools import product, permutations
from string import ascii_letters, digits
count = 0

def Convert_to(num, base):
    temp = ""
    alphabet = digits+ascii_letters
    while num>0:
        temp=alphabet[num%base]+temp
        num//=base
    return temp


# #720
# for res in permutations("MARINA"):
#     if res[0] != "A" or res[0] != "I":
#         count+=1
# print(count)
#
# arr1 = []
# arr2 = []
#
# for res in product("KONEC", repeat = 5):
#     arr1.append(res)
#
# for res2 in product("DRAKON", repeat = 5):
#     arr2.append(res2)
#
# for x in arr1:
#     if not(x in arr2):
#         count+=1
# for x in arr2:
#     if not(x in arr1):
#         count+=1
#
# print(count)

def sosed(num):
    if num.count("0") > 0: return False
    for x in range(len(num)-1):
        if (int(num[x])%2==0 and int(num[x+1])%2==0) or (int(num[x])%2!=0 and int(num[x+1])%2!=0):
            return False
    for x in range(len(num)):
        if num.count(str(x))>3:
            return False
    return True


# for x in range(100000,500000000):
#     res = Convert_to(x,9)
#     if len(res) == 9:
#         if sosed(res): count+=1
#     if len(res) > 9: break
# print(count)
#
# tempCount = 0
# for res in product("АВИКПРЧЫ", repeat = 5):
#     tempCount+=1
#     res = "".join(res)
#     if tempCount == 5:
#         tempCount = 0
#         continue
#     count+=1
#     for perm in permutations("ПРВЧК"):
#         perm = "".join(perm)
#         if res == perm:
#             print(count)
#             break
#     else: continue
#     break

# print(sorted("1DBA2")[::-1])
#
# def F(num):
#     if "".join(sorted(num)[::-1]) == num and len(set(num)) == len(num):
#         print(num)
#         return True
#     return False
#
# print(hex(5000000))
#
# for x in range(1,5000000):
#     res = hex(x)[2:]
#     if len(res) > 5: break
#     if len(res) == 5 or len(res) == 3:
#         if F(res):
#             count+=1
# print(count)

# for res in product("ЯЩЕР", repeat = 5):
#     if 0<res.count("Е") <= 3:
#         count+=1
# print(count)

# def F(num):
#     temp = 0
#     for x in num:
#         if int(x)%2==0:
#             temp+=1
#     if temp != 2: return False
#     for x in range(len(num)-1):
#         if (int(num[x])%2!=0 and int(num[x+1])==7) or (int(num[x+1])%2!=0 and int(num[x])==7): return False
#     return True
#
# print(oct(3000000)[2:])
#
# for x in range(1000,3000000):
#     res = oct(x)[2:]
#     if len(res) == 7:
#         if F(res):
#             count+=1
# print(count)

# for res in product("AGDILNRY", repeat = 6):
#     count+=1
#     if res.count("D") == 3 and res[0]!="Y" and count%2==0:
#         print(res,count)

# def F(num):
#     if num.count("2") != 1:
#         return False
#     for x in range(len(num)-1):
#         if (int(num[x])%2 == 0 and int(num[x+1]) == 2) or (int(num[x+1])%2 == 0 and int(num[x]) == 2):
#             return False
#     return True
#
#
# for x in range(1000,1000999):
#     res = Convert_to(x,6)
#     if len(res)==7:
#         if F(res):
#             count+=1
#     if len(res)>7: break
# print(count)


#
def SumIndex(num):
    temp=0
    f = "AEЕ"
    for x in num:
        if x in f:
            temp+=num.index(x)+1
    return temp

# for res in permutations("ПАЙТОН"):
#     if SumIndex(res) == 6:
#         print(res)
#         count+=1
# print(count)
# arr = []
#
# for res in permutations("ASSEMBLЕR"):
#     if SumIndex(res) == 9:
#         res = "".join(res)
#         res = res.replace("Е","E")
#         arr.append(res)
#         count+=1
# print(len(set(arr)))

for res in product("123456", repeat = 18):
    print("".join(res))

def CountGS(res):
    tempgl, tempsg = 0,0
    gl = "EAI"
    sl = "PVLMY"
    for x in res:
        if x in gl: tempgl+=1
        elif x in sl: tempsg+=1
    return tempgl==tempsg

for res in product("PILAEVA", repeat = 18):
    res = "".join(res)
    if res[:8] == "PILAEVA" and CountGS(res):
        count+=1
print(count)