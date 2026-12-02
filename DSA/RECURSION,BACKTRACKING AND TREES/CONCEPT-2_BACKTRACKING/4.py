##leetcode 46:PERMUTATIONS
nums=[1,2]
result=[]
def backtrack(path,used):
    if len(nums)==len(path):
        result.append(path.copy())
        return
    for num in nums:
        if num in used:
            continue
        used.add(num)
        path.append(num)
        backtrack(path,used)
        path.pop()
        used.remove(num)
backtrack([],set())
# 'return' sirf ek function (def) ke andar hi kaam karta hai, aur yeh line 'backtrack' function se bahar hai.
# Kyunke humne koi outer function nahi banaya aur 'result' bahar (global) hai, is liye 'return result' ki jagah
# 
#  'print(result)' likha hai.
print (result)        
