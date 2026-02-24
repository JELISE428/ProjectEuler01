#Python 3.14.3 pip 25.3

sum = 0
target_num = 1000

for i in range(1, target_num, 1):
    if i % 3 == 0 or i % 5 == 0:
        sum+=i  

print(sum)
#02/24/2026