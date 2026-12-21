"""Propose first order corrections on the affine base, then enclose the
three-trial Dirichlet forms by integer integration and radial Taylor bounds.
"""
from affine5_points import R, PI, TARGET, Fan, CELLS, np, Integrals, quantize
from affine5_metric import transformed
from affine5ext_jet import Jet, norm
import time

L0=R('20.10628')


def physical(x,y):
    u,b=x[0]+1j*x[1],x[2]+1j*x[3]
    c=-(y[0]+1j*y[1])/(1+np.sqrt(1-y@y))
    a=u+c*np.conjugate(b)
    d=b+c*np.conjugate(u)
    return [a.real,a.imag,d.real,d.imag,c.real,c.imag]


def derivatives(fan,step=2.e-5):
    # The alignment of the numerical eigenspace only selects trial functions.
    origin=np.zeros(4)
    h0,K0,M0,l0,v0=fan.solve(np.zeros(6))
    def dev(x,y):
        h=np.array(transformed([R(float(z)) for z in x]+[0,0], float(y[0]), float(y[1])),float)
        K=fan.primal.stiffness(h)
        M=fan.primal.density(h)
        V=v0[:,1:3]
        D=V.T@((K-l0[1]*M)@V)
        return np.array([.5*(D[0,0]-D[1,1]),D[0,1]])
    J=np.array([dev(origin,y)-dev(origin,[0.,0.]) for y in np.eye(2)]).T
    lin=np.array([(dev(x,[0.,0.])-dev(-x,[0.,0.]))/(2*step) for x in np.eye(4)*step]).T
    slope=np.linalg.solve(J,-lin)
    def sol(x):
        y=slope@x
        h,K,M,e,V=fan.solve(physical(x,y))
        rot=V[:,1:3].T@(M0@v0[:,1:3])
        a,_,b=np.linalg.svd(rot)
        U=V[:,0].copy()
        if U@(M0@v0[:,0])<0:
            U=-U
        Z=V[:,1:3]@(a@b)
        S=fan.residual(h,U,e[0])[1]/e[0]
        return U,Z[:,0],Z[:,1],S
    Q=[sol(origin)]
    for x in np.eye(4)*step:
        p,m=sol(x),sol(-x)
        Q.append([(u-v)/(2*step) for u,v in zip(p,m)])
    print('linear metric guess',slope)
    return list(map(list,zip(*Q)))


class Integrator:
    def __init__(self,fan,proposals,snapped=False):
        C=proposals if snapped else [[quantize(x) for x in row] for row in proposals]
        assert len(C)==4 and all(len(group)==len(C[0]) for group in C)
        assert all(len(v)==space.dim for group,space in zip(C,[fan.primal]*3+[fan.dual]) for v in group)
        gram=Integrals(fan)
        self.rows=[]
        self.length=len(C[0])
        for k,(_,_,sign) in enumerate(CELLS):
            vec=[]
            for i,row in enumerate(C[:3]):
                P=[gram.block(fan.primal,x,k) for x in row]
                if i==0:
                    primitive=[-v[3] for v in P]
                for j in range(3):
                    vec.extend(v[j] for v in P)
            streams=[gram.block(fan.dual,x,k) for x in C[3]]
            vec.extend(sign*v[1] for v in streams)
            vec.extend(-sign*v[0] for v in streams)
            vec.extend(primitive)
            self.rows.append(gram.gram(vec))

    def evaluate(self,geom):
        K=[[None]*3 for _ in range(3)]
        M=[[None]*3 for _ in range(3)]
        T=0
        for k,((d,a,b,c),G) in enumerate(zip(geom,self.rows)):
            prod=lambda i,j:Jet.family_product(G,self.length,i,j)
            for i in range(3):
                for j in range(i+1):
                    p,q=3*i,3*j
                    u=a*prod(p,q)+b*(prod(p+1,q)+prod(p,q+1))+c*prod(p+1,q+1)
                    z=d*prod(p+2,q+2)
                    K[i][j]=K[j][i]=u if k==0 else K[i][j]+u
                    M[i][j]=M[j][i]=z if k==0 else M[i][j]+z
            T+=(c*prod(9,9)-2*b*(prod(9,10)+d*prod(9,11))
                +a*(prod(10,10)+2*d*prod(10,11)+d*d*prod(11,11)))
        return K,M,T


def lincomb(a,b,c):
    return [[x+y*b+z*c for x,y,z in zip(*r)] for r in zip(*a)]


def minus(a,b):
    return [[x-y for x,y in zip(u,v)] for u,v in zip(a,b)]


def avg(A):
    return (A[1][1]+A[2][2])/2


def dev(A):
    return [(A[1][1]-A[2][2])/2,A[1][2]]


def forms(itr):
    x=[Jet.variable(i) for i in range(4)]+[R(0),R(0)]
    g=transformed(x,0,0)
    area=sum(r[0] for r in g)/2
    K,M,T=itr.evaluate(g)
    H=[K]
    cost=[T]
    for m in ((1,0),(0,1)):
        h,_,w=itr.evaluate(transformed(x,*m))
        H.append(minus(h,K))
        cost.append(w-T)
    return H,M,cost,area


def center(H,M):
    k=H[0]
    b0,b1=[a-L0*b for a,b in zip(dev(k),dev(M))]
    (a,c),(b,d)=dev(H[1]),dev(H[2])
    det=a*d-b*c
    z0=(b*b1-d*b0)/det
    z1=(c*b0-a*b1)/det
    return z0,z1


def analyze(itr,radius,order=6,rmin='.0004',verbose=True,safety='2',edge=None):
    Jet.init(order, R(radius))
    r,R0=Jet.radius,R(rmin)
    assert r>R0
    H,M,cost,area=forms(itr)
    z,w=center(H,M)
    K=lincomb(H,z,w)
    Q=cost[0]+cost[1]*z+cost[2]*w
    d=1-z*z-w*w
    e,m=K[0][0],M[0][0]
    safety=R(safety)
    assert safety>=2
    F=safety*e*Q-(safety-1)*m*m*d
    G=TARGET*e*m*d
    B=[[F*a-G*b for a,b in zip(x,y)] for x,y in zip(K,M)]
    assert d>0 and m>0 and e>0 and F>0 and area>0
    gamma=norm([z.absolute(),w.absolute()])
    mult=(safety-1)/safety
    fk=max((m.lower()*(1-gamma)*mult-e.upper()*R('.0498')*(1+R(2).sqrt()*r/R('.8'))**2).lower(),
           (2*m.lower()*PI*R('2.4048')**2*d.lower().sqrt()*mult-e.upper()*area.upper()).lower())
    pivot=(-B[0][0]).lower()
    assert pivot>0 and fk>0
    trace=avg(B)
    anis=norm([u.scaled(2,R0) for u in dev(B)])
    via_mass=(L0*F-G).absolute()*norm([u.scaled(2,R0) for u in dev(M)])
    anis=min(anis,via_mass)
    schur=sum(t.scaled(1,R0)**2 for t in B[0][1:])/pivot
    inner=trace.quadupper(R0)+anis+schur
    if verbose:
        print('metric',z.report(),w.report())
        print('determinant lower',d.lower().str(7),'pivot lower',pivot.str(7),'gap slack',fk.str(6))
        print('eta scaled numerator',(e*Q-m*m*d).report())
        print('trace',trace.report())
        print('quadratic', {k:float(v) for k,v in trace.terms[2].items()})
        print('anisotropic jets',*[x.report() for x in dev(B)])
        print('coupling jets',*[x.report() for x in B[0][1:]])
    print('center',radius,order,'trace',trace.quadupper(R0).str(7),
          'anisotropy',anis.str(7),'projection',schur.str(7),'total',inner.str(8))

    # A fixed trial direction for each metric ray.
    D=max((2*(j*PI/5).sin()+2*R(2).sqrt()*r*abs((2*j*PI/5).sin())).upper() for j in (1,2))
    Le=2*TARGET*(PI/D)**2
    if edge is not None:
        return inner,edge(H,M,Le,r,verbose)
    def sup(v):
        return norm([x.absolute() for x in v])
    def bound(a,b):
        return (a.upper()+sup(b)).upper()
    A=minus(H[0],[[Le*x for x in row] for row in M])
    piv=-bound(A[0][0],[h[0][0] for h in H[1:]])
    assert piv>0
    base=bound(avg(A),[avg(h) for h in H[1:]])
    (a,c),(b,d)=dev(H[1]),dev(H[2])
    a0,b0,c0,d0=[x.c for x in (a,b,c,d)]
    split=2*abs(a0*d0-b0*c0)/(norm([a0+d0,b0-c0])+norm([a0-d0,b0+c0]))
    split-=norm([v.variation() for v in (a,b,c,d)])
    split-=sup([x-L0*y for x,y in zip(dev(H[0]),dev(M))])
    err=abs(L0-Le)*sup(dev(M))
    coupling=sup(A[0][1:])+sup([v for h in H[1:] for v in h[0][1:]])
    outer=base-split+err+coupling**2/piv
    print('edge',radius,order,'pivot',piv.str(6),'base',base.str(6),'split',split.str(6),
          'mass',err.str(6),'projection',(coupling**2/piv).str(6),'total',outer.str(7))
    return inner,outer


def demo():
    t0=time.monotonic()
    fan=Fan(10,10)
    itr=Integrator(fan,derivatives(fan))
    print('prepared',round(time.monotonic()-t0,2))
    inner,outer=analyze(itr,'.04',7)
    assert inner<0 and outer<0
    print('PASS')
    print('total seconds',round(time.monotonic()-t0,2))


if __name__=='__main__':
    demo()
