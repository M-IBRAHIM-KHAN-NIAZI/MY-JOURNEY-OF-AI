##LEET CODE 39 : COMBINATION SUM
def combination_sum(nums,target):
    result=[]
    def backtrack(start,rem,path):
        if rem==0:  #WHEN THIS CONDITION BECOMES TRUE IT MEANS WE HAVE FIND THE CORECT PATH FOR OUR TARGET   
            result.append(path.copy())
            return
        if rem<0: # PRUNING: IT MEANS OUR TARGET EXCEEDS 
            return

        for i in range(start,len(nums)):
            path.append(nums[i])
            backtrack(i,rem-nums[i],path)
            path.pop()
    backtrack(0,target,[])
    return result
print(combination_sum([2,3],5))        
            