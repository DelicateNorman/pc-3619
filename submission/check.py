"""Ball arithmetic checks for the moving boundary and two TE poles."""
from flint import acb, arb, ctx
ctx.prec=160
i=acb(0,1)
n=2+i/8
def h(z,s=1):
    return (n*z).cos()+((n-1/n)/z-s*i*n)*(n*z).sin()
def S(z):
    return (-2*i*z).exp()*h(z,-1)/h(z)
def derivative(z):
    return (-n-(n-1/n)/z**2)*(n*z).sin()+n*((n-1/n)/z-i*n)*(n*z).cos()
def ray(t):
    return (2*i*arb.pi()*t).exp()
def check(cond):
    if not cond: raise ArithmeticError("certificate mismatch")

def circle(c,r,N,target,M):
    # On each subarc h lies in a box disjoint from zero. Hence the
    # principal argument increment between endpoints is valid.
    v=h(c+r)
    total=arb(0)
    for j in range(N):
        t=arb(2*j+1,1)/(2*N)
        z=c+r*ray(t)
        check(abs(h(z))>0)
        if M: check(abs(S(z))<M)
        nxt=h(c+r*ray(arb(j+1)/N))
        a=(nxt/v).arg()
        check(abs(a)<arb.pi())
        total+=a
        v=nxt
    check(abs(total/(2*arb.pi())-target)<arb('0.001'))

centers=[acb('1.395700896430160358281953997841','-0.284083180130264698144536462415'),
         acb('3.014873625438527856670100594276','-0.442062091363010155649907799969')]
r=arb('1e-24')
c=arb('2.2')
R=arb('1.7')
circle(c,R,2048,2,10000)
check(abs(centers[0]-centers[1])>2*r)
poles=[]
for z in centers:
    check(abs(z-c)+r<R)
    circle(z,r,128,1,None)
    w=z+acb(arb(0,r),arb(0,r))
    check(abs(h(w,-1))>0 and abs(derivative(w))>0)
    residue=(-2*i*w).exp()*h(w,-1)/derivative(w)
    poles.append((w,residue))
    print("pole",w.str(12),"residue",residue.str(12))
def selected(z):
    return sum(res/(z-w) for w,res in poles)
def intensity(z,f=S):
    return f(z)*f(z.conjugate()).conjugate()
a=arb(1)
b=arb('3.4')
def power(p,f=S):
    # The Schwarz reflection is holomorphic as a function of z.
    t=1+p
    v=acb.integral(lambda z,analytic:intensity(t*z,f),a,b,
                   abs_tol=arb('1e-16'),rel_tol=arb('1e-16'))/(b-a)
    check(v.is_finite() and v.imag.contains(0))
    return v.real

for j in range(2048):
    t=1+arb(2*j+1,1)/(2*2048*100)
    check(a*abs(S(t*a))**2>b*abs(S(t*b))**2)
lo=arb('0.00665267768')
hi=arb('0.00665267769')
def bracket(lo,hi):
    check(0<lo and lo<hi and hi<arb('0.01'))
    P=power(0)
    check(P-power(lo)<arb('0.003') and P-power(hi)>arb('0.003'))
    return P
p0=bracket(lo,hi)
print("baseline",p0.str(14),"threshold strictly inside",lo.str(12),hi.str(12))
pole_power=power(0,selected)
check(arb("0.38162")<pole_power and pole_power<arb("0.38164"))
check(arb("0.40266")<p0 and p0<arb("0.40268"))
print("power from principal parts alone",pole_power.str(12))
# With no contour background the endpoint term is positive. Enclose
# d(t*P)/dt between 0 and P(0)/1.01; hence t*P>=P(0) and P'<0.
for j in range(2048):
    t=1+arb(2*j+1,1)/(2*2048*100)
    slope=(b*abs(selected(t*b))**2-a*abs(selected(t*a))**2)/(b-a)
    check(slope>0 and slope<pole_power/arb('1.01'))
def truncated_bracket(l,h):
    check(pole_power-power(l,selected)<arb('0.003'))
    check(pole_power-power(h,selected)>arb('0.003'))
pl=arb('0.00839088006')
ph=arb('0.00839088008')
truncated_bracket(pl,ph)
check(pl>arb('1.26')*hi and ph<arb('1.27')*lo)
print("principal parts alone: first crossing strictly between",pl.str(12),ph.str(12))
try: truncated_bracket(lo,hi)
except ArithmeticError: print("rejected full-response bracket for pole-only test")
else: raise ArithmeticError("failed pole-only control")
rho=arb('1.234')/R
err=10000*rho**160/(1-rho)
check(err<arb('1e-17'))
print("Taylor amplitude remainder",err.str(5))
# Shape certificate for every pattern in the ball, radius <=2.
k=b
G=1+(1+k*4/3)*k**2*16/2
C=k*4+(k*4)**2/2
W=(G**2+C**2).sqrt()
U=(2*k**3*8/3).sqrt()+W*abs(n*n-1)/(2*(n*n).imag.sqrt())
def shape(p):
    t=4*p
    return 4*U**2*abs(n*n)*t*(3+t)/(1-t)*(1+t).sqrt()/(1-t)
floor=arb('1e-11')
check(shape(floor)<arb('0.00249'))
print("geometry-uniform test at",floor.str(5),"power bound",shape(floor).str(7))
for bad in [lambda:circle(c,R,2048,1,None),lambda:circle(c,R,2048,2,1),
            lambda:bracket(arb('0.005'),arb('0.006')),
            lambda:check(shape(arb('1e-8'))<arb('0.003'))]:
    try: bad()
    except ArithmeticError: continue
    raise ArithmeticError("bad certificate accepted")
print("rejected four altered certificates")
