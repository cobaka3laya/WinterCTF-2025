#!/usr/bin/python3
import random

f = open("flag.txt", "r").read()
sad = random.randint(0, 500)

random.seed(sad)
l = list(f[:-1])

random.shuffle(l)

print(''.join(l))