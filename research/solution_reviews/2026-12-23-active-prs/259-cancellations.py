"""Replay the Pleijel rational identities with SymPy 1.13.3."""

from sympy.polys.fields import field
from sympy import QQ

K,x,y,m,sigma,kappa=field("x,y,m,sigma,kappa",QQ)
t=x**2
q=1+t
d=(1-t)/2
r=1+y
z=m/q
alpha=(sigma-m)/d
beta=2-z
eta=(alpha+3*z-2)/t
j0=2+alpha+(1-3*t)*z/q
v=6*t*t-2*t-1
j=j0+kappa*v
mdot=(q*(1-t-sigma+m)/d-6*d*z)/x
a=x*(1+(1-alpha/2)*y/r)+kappa*x*y*q*((4*t+2)*y+3*t-3)/(4*r**2)
b=3+(1-alpha/2-z)*y/r+kappa*y*((8*t*t+4*t)*y+11*t*t+6*t-1)/(4*r**2)
A=-(alpha+beta*y)/r**2-kappa*((2*t*t-t-1)*y*y-(t*t+9*t+6)*y+3-3*t*t)/(2*r**3)
B=-x*eta/r**2+kappa*x*((7*t+1)*y+15*t+9)/(2*r**3)
h=sigma-m/r+kappa*(q**3/r**2-q*(q*q+12*t)/(4*r))
F=y*h/r

def X(f):
    return f.diff(x)+mdot*f.diff(m)
def bracket(f,s):
    return -(s*f+x*X(f))/2-r*f.diff(y)

G0=1-x*a+d*X(a)+2*x*y*bracket(a,1)+(y-d)*b+x*y*X(b)+2*y*d*bracket(b,2)
G1=2*bracket(a,1)+X(b)-2*x*A+d*X(A)+2*x*y*bracket(A,4)+(y-2*d)*B+x*y*X(B)+2*y*d*bracket(B,5)
G2=2*bracket(A,4)+X(B)-A/y
E0=4*y*a.diff(y)+2*y*d*B+X(F)
E1=4*y*b.diff(y)-2*d*A-4*x*y*B+2*bracket(F,0)
c=alpha+3*kappa*(1-t*t)/2
g=2+3*z*(1+5*t)/q+(2-4*t)*eta
W=c+(alpha+g-j0+kappa*((-9*t*t+18*t-15)/2-v))*y+(g-j0+kappa*(3*t*t-t-2-2*v))*y*y
M=d*c+(2*sigma-2*kappa*q**3)*y+(sigma+m+kappa*q*(t*t+14*t+1)/4)*y*y
V=c+(2*beta+kappa*(2*t*t-9*t-9))*y+(2*beta-alpha+kappa*(7*t*t+6*t+3)/2)*y*y
T=x*y*(2*eta-kappa*(19*t+13))+x*y*y*(2*eta-kappa*(7*t+1))
checks={
    "G0":G0,"G1":G1,"E0":E0,"E1":E1,
    "G2":G2-j/r-W/(y*r**3),
    "F_y":F.diff(y)-M/r**4,
    "U":A+y*A.diff(y)+V/r**4,
    "T":y*B.diff(y)-T/r**4,
    "j0":j0-(4-X(t*z)/x)
}
for name,residual in checks.items():
    assert residual == 0, name
    print(name, "verified")
