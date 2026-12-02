## LC 90 :SUBSETS II
nums=[1,2,2] 
nums.sort()
result=[]

def backtrack(start,path):
    
    result.append(path.copy()) # Photocopy save karta hai taake baad mein path.pop() se saved answer khali na ho jaye
    # idr return esliye nahi likha coz jab start, len nums ka index jese ke 2,2 same ata hu tu automatically u-turn 
    # marleta ha
    

    for i in range(start,len(nums)):
        if i>start and nums[i]==nums[i-1]:# Jab naya room khulta hai (i == start), toh duplicate value pehli baar
            # allow hoti hai taake neeche depth mein [1, 2, 2] ban sake.
        # Lekin jab neeche se U-turn (unwinding) le kar wapas isi room ke loop mein aate hain (i > start) aur phir wahi
        #  same number milta hai,
        # toh 'continue' usko yahin skip kar deta hai taake ek hi jaisi duplicate branch dobara na bane.
                continue
        path.append(nums[i])
        backtrack(i+1,path)
        path.pop()
backtrack(0,[])    
print(result)