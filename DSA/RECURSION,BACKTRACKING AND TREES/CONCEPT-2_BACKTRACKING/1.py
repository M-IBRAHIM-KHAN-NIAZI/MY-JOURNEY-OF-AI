##leetcode 78 :subsets ##
nums=[1,2,]
result=[]

def backtrack(start,path):
    
    result.append(path.copy()) # Photocopy save karta hai taake baad mein path.pop() se saved answer khali na ho jaye
    # idr return esliye nahi likha coz jab start, len nums ka index jese ke 2,2 same ata hu tu automatically u-turn 
    # marleta ha
    for i in range(start,len(nums)):
        path.append(nums[i])
        backtrack(i+1,path)
        path.pop()
backtrack(0,[])    
print(result)

    

