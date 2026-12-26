"""Analytic controls only. No network inference or accuracy measurements."""
from itertools import product
from math import ceil
from statistics import mean

for stride in (4, 8):
    for delta in (-1, 1):
        centers = [stride*i + stride//2 for i in range(32)]
        changed = sum(p//stride != (p+delta)//stride for p in centers)
        print(f"stride={stride}, shift={delta:+}, changed source indices={changed}/{len(centers)}")
        assert changed == 0

# Same detection and score. Only the output coordinate moves by one pixel.
for radius in (4, 8):
    # Original GT x=20, prediction x=20-radius. Shift image and GT right by 1.
    before, after = 20, 21
    pred = 20-radius
    states = [abs(g-p)<=radius for g,p in [(before,pred),(after,pred),(after,pred+1)]]
    assert states == [True, False, True]
    print(f"radius={radius}, original/fixed/reference-only matched={states}")

# Two neighboring cells with a single randomly directed counting error.
errors = [(1,-1),(-1,1)]
marginal = sum(mean(row[i]**2 for row in errors) for i in range(2))
joint = mean(sum(row)**2 for row in errors)
print(f"sum of second moments={marginal}, merged second moment={joint}")
assert (marginal,joint)==(2,0)
print("rectangles",sum(1 for a,b,c,d in product(range(5),repeat=4) if a<b and c<d))
print("90% split conformal rank at n=500",ceil(501*.9))
