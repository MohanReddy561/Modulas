import random
# random() - returns value between 0.0 to 1.0
# randint(a,b) - It returns the value between a and b inclusive
# choice(seq) - It randomly select element from seq
# choices(seq,k) - It randomly selecyts the k size elements from seq
# shuffle(seq) - It shuffles the seq
print(random.random())
print(random.randint(1,6))
print(random.randrange(9,99))
print(random.choice([1,2,3,'a','b']))
print(random.choices([1,2,3,'a','b'], k = 3 ))
l = [1,2,3,'a','b']
random.shuffle(l)
print(l)


import sys
#getsizeof(object)-it retuns of the object in bytes
#version-it retuns the python version
#executable-it retuns file path execution
#sys.exit()-stop execution immediantly
#sys.platform-it retuns the current system operating system
print(sys.getsizeof(45))
print(sys.getsizeof("Mohan"))
print(sys.getsizeof([]))
print(sys.getsizeof(()))
print("Python version:",sys.version)
print("",sys.version)
print("operating system is:",sys.platform)
sys.exit()
print("program done")


import math
print(math.factorial(89))
print(math.sqrt(15))
print(math.ceil(5.2))
print(math.trun(4.59))