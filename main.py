
from counter import Counter
counter = Counter(10)
#we need to try the exception how they work this is important to one who learn AI Eangineering 
# Instantiate the counter
counter = Counter(10)

# 1. Get the iterator object
counter_iter = iter(counter) 

# 2. Infinite loop to manually pull values
while True:
    try:
        # Manually fetch the next value
        i = next(counter_iter)
        print(i)
    except StopIteration:
        # 3. Catch the exception and break out of the loop safely
        print("\n[System Notification] StopIteration caught! Stream finished seamlessly.")
        break
