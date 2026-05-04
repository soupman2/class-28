class pair:
    def pairsum(self, nums, target):
        lookup={}

        for i, num in enumerate(nums):
            if target - num in lookup:
                return (lookup[target-num],i )
            lookup[num]=i


value =  int(input("enter sum: "))
print("index1=%d, index2=%d" % pair().pairsum((1,2,4,8,16,32,64,128,256,512,1024),value))