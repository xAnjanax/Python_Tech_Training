# re do
def check_prime(n): 
    if n == 1: 
        return False 
    else: 
        for i in range(1, n): 
            if n / i == 0: 
                return False 
            else: 
                return True 

print(check_prime(5))