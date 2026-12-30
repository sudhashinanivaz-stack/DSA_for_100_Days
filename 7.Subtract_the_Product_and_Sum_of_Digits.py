class Solution(object):
    def subtractProductAndSum(self, n):
        product=1
        sum=0
        while n>0:
            last_digit= n%10
            n=n//10
            product=product*last_digit
            sum=sum+last_digit
        Result=product-sum
        return Result
