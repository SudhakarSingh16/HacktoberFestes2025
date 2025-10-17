

def smallestNumber(s, d):
    
   
    start = 10**(d - 1)
    
    
    end = 10**d - 1

    
    for num in range(start, end + 1):
        
        sum_digits = 0
        x = num

        
        while x > 0:
            sum_digits += x % 10
            x //= 10

        
        if sum_digits == s:
            return str(num)

    
    return "-1"


if __name__ == "__main__":
    
    s, d = 9, 2
    
    print(smallestNumber(s, d))
