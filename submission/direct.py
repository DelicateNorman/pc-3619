"""Independent spherical waves, volume reaction and contour quadrature."""
import numpy as np
from scipy.special import spherical_jn, spherical_yn
from scipy.integrate import quad
from scipy.optimize import brentq

n=2+0.125j
def riccati(x,sign):
    j=spherical_jn(1,x)
    d=spherical_jn(1,x,derivative=True)
    if sign:
        j+=1j*sign*spherical_yn(1,x)
        d+=1j*sign*spherical_yn(1,x,derivative=True)
    return x*j,j+x*d

def wave(x):
    w,d=riccati(n*x,0)
    vi,di=riccati(x,-1)
    vo,do=riccati(x,1)
    # vi + s vo = c w, di + s do = c n d
    return np.linalg.solve(np.array([[vo,-w],[do,-n*d]]),-np.array([vi,di]))

def radial(k,r,p):
    x=k*r
    s,c=wave((1+p)*k)
    if r<1+p:
        f,d=riccati(n*x,0)
        f,d=c*f,c*n*d
    else:
        u,du=riccati(x,-1)
        v,dv=riccati(x,1)
        f,d=u+s*v,du+s*dv
    norm=0.5j*k**0.5
    return norm*f/r,norm*k*d

def reaction(k,p):
    def integral(r):
        if r<1:
            t=w=1+p
            eps=n*n
        else:
            x=r-1
            t=1+p*(1-3*x**2+2*x**3)
            w=t+r*p*(-6*x+6*x**2)
            eps=1
        a,da=radial(k,r,0)
        b,db=radial(k,r*t,p)
        e=-a*b*t*eps*(w-1)
        h=-(da*db*t*(w-1)+2*a*b*(t**2-w))/(k*k*r*r*t)
        return 2j*r*r*(e+h)
    return quad(integral,0,2,points=[1],complex_func=True,epsabs=1e-12)[0]

def power(p):
    return quad(lambda k:abs(wave((1+p)*k)[0])**2,1,3.4,epsabs=1e-13,epsrel=1e-13)[0]/2.4
if __name__=='__main__':
    if not __debug__: raise RuntimeError("requires assertions")
    a=power(0)
    threshold=brentq(lambda p:power(p)-a+.003,0,.01,xtol=1e-15)
    assert .00665267768<threshold<.00665267769
    print("direct matching: power, first crossing",a,threshold)
    for k in [1,1.4,2.4,3,3.4]:
        p=.01
        diff=wave(k*(1+p))[0]-wave(k)[0]
        test=reaction(k,p)
        print("volume reaction error",k,abs(diff-test))
        assert abs(diff-test)<1e-11
    # Reconstruct the coherent amplitude by outer moments and two small contours.
    u=np.exp(2j*np.pi*np.arange(512)/512)
    z=2.2+1.7*u
    moments=np.fft.fft([wave(w)[0] for w in z])[:160]/len(z)
    data=[]
    for c in (1.4-.28j,3.01-.44j):
        local=c+.08*u
        values=np.array([wave(w)[0] for w in local])*.08*u
        res=values.mean()
        data.append((np.mean(values*local)/res,res))
    def modal(z):
        return (np.polynomial.polynomial.polyval((z-2.2)/1.7,moments)+
                sum(res/(z-pole) for pole,res in data))
    x,w=np.polynomial.legendre.leggauss(192)
    k=2.2+1.2*x
    error=max(abs(modal(y)-wave(y)[0]) for y in k)
    print("QNM plus contour max grid discrepancy",error)
    assert error<1e-11
    def pm(p):
        return w@(abs(modal(k*(1+p)))**2)/2
    crossing=brentq(lambda p:pm(p)-pm(0)+.003,0,.01,xtol=1e-15)
    assert abs(crossing-threshold)<1e-12 and abs(pm(0)-a)<1e-12
    print("contour: power, crossing",pm(0),crossing)
    def no_background(p):
        v=k*(1+p)
        return w@(abs(sum(res/(v-pole) for pole,res in data))**2)/2
    pole0=no_background(0)
    pole_crossing=brentq(lambda p:no_background(p)-pole0+.003,0,.01,xtol=1e-15)
    assert .00839088006<pole_crossing<.00839088008 and .38162<pole0<.38164
    print("principal parts alone: power, first crossing, ratio",pole0,pole_crossing,pole_crossing/crossing)
    # A lossless permittivity change in direct contact with a lossy sphere.
    # Solve the four matching equations independently of the volume identity.
    worst=0.
    for k in [1.,1.4,2.4,3.,3.4]:
        for p in [-.001,.001]:
            m=np.sqrt(1+p)
            def trace(index,r,mode):
                f,d=riccati(complex(k*r*index),mode)
                return np.array([f,index*d])
            M=np.zeros((4,4),complex)
            M[0:2,0]=trace(n,1,0)
            for idx,sgn in [(1,-1),(2,1)]:
                M[0:2,idx]=-trace(m,1,sgn)
                M[2:4,idx]=trace(m,2,sgn)
            M[2:4,3]=-trace(1,2,1)
            core,minus,plus,refl=np.linalg.solve(M,np.r_[0,0,trace(1,2,-1)])
            def shell(r):
                e=(minus*trace(m,r,-1)[0]+plus*trace(m,r,1)[0])*.5j*k**.5/r
                return -2j*r*r*e*p*radial(k,r,0)[0]
            vol=quad(shell,1,2,complex_func=True,epsabs=1.e-13)[0]
            diff=refl-wave(k)[0]
            worst=max(worst,abs(diff-vol))
            assert abs(diff-vol)<1e-11
    print("ten lossless contact checks, maximum reaction error",worst)
