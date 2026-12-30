#Find Remainder (TL;DR): Given T pairs of numbers (A, B), print the remainder of A ÷ B (A % B), one per line.
x=int(input())
for _ in range(x):
    a,b=map(int,input().split())
    print(a%b)