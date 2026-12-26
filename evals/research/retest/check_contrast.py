"""Synthetic diagnostic, no trained model or measured performance."""
from math import sqrt

def contrast(f):
    return 0.5*(f(15)+f(17))-f(16)

# Non-periodic curvature can mimic a local trough within the tested range.
# A single local dip with a flat background.
dip = lambda d: .05 - .02*max(0,1-abs(d-16)/2)**2
for f in (lambda d:.01*d,dip):
    print('C(15,16,17)', [f(d) for d in (15,16,17)],'contrast',round(contrast(f),4))
assert abs(contrast(dip)-.015)<1e-10
assert abs(contrast(lambda d:.01*d))<1e-10
print('SD ceiling for 152 images under proposed heuristic:',sqrt(152)*.01/2.8)
