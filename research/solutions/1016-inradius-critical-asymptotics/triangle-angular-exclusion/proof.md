# An angular exclusion region for planar triangles (AIM 1016)

Set $`p=4,\ q=\infty,\ R_T=1`$ in AIM 1016. Denote the Dirichlet frequency by $`E(T)=\inf\int_T|\nabla u|^4/\|u\|_\infty^4`$ over nonzero compactly supported smooth functions, and let $`S=\mathbb R\times(-1,1)`$. We prove
```math
E(T)>1.2649\quad\text{if every angle of }T\text{ is at least }42^\circ,
\qquad E(S)<1.264.
```
In particular, every such triangle is strictly worse than the strip benchmark (which can be approached in bounded inradius-one rectangles). Any triangle improving on the strip must have a smaller angle. This is an exclusion region, not a proof of the optimum. The length cutoff for a *five-percent* improvement in #265 is a different necessary condition. The present proof does not require that result.

## 1. An angle-dependent lower bound valid at every peak

Let $`a_i`$ be the vertex angle opposite face $`i`$, $`s_i=\sin a_i`$, $`w_i=s_i/\sum_j s_j`$ its side length divided by perimeter, and $`d_i`$ the distance from any interior point $`x`$ to that face's supporting line. With inradius one the area identity obtained by splitting into triangles with common apex $`x`$ is $`\sum_i w_i d_i=1`$.

Normalize the absolute maximum of a test function to 1 and take $`x`$ at that maximum (change its sign if needed). Along a ray of length $`R(e)`$ from $`x`$ to the boundary, radial Hölder and the zero boundary value give
```math
\int_0^{R(e)}|\partial_r u|^4r\,dr
\ge \left(\int_0^{R(e)}r^{-1/3}dr\right)^{-3}
=\frac{8}{27R(e)^2}.
```
Writing $`n_i`$ for the outward normal, on the angular sector nearest $`n_i`$ the scalar product $`n_i\cdot e`$ is nonnegative and $`R(e)\le d_i/(n_i\cdot e)`$ if that scalar product is positive. Adjacent outward normals have angular gap $`\pi-a_j`$ for the angle at the shared vertex; the two half-gaps bound the sector. Integrating $`\cos^2`$ over it gives $`C_i=(\pi+a_i+s_j+s_k)/4`$ for $`\{i,j,k\}=\{1,2,3\}`$. The angular integral is therefore bounded below by $`\sum_i C_i/d_i^2`$. Weighted Hölder gives
```math
\left(\sum_i C_i^{1/3}w_i^{2/3}\right)^3
\le \left(\sum_i C_i/d_i^2\right)\left(\sum_i w_i d_i\right)^2.
```
This eliminates the unknown peak location and yields the shape-only lower bound
```math
E(T)\ge\frac8{27}\left(\sum_i (C_i w_i^2)^{1/3}\right)^3.
```
The argument uses standard ray-Hölder geometry, not uniqueness or a numerical minimizer.

## 2. A rational cover of the angle region

Sort the angles $`A\le B\le C`$, measured in degrees here. Cover $`42\le A\le60,\ A\le B\le(180-A)/2,\ C=180-A-B`$ by cells indexed by $`i=\lfloor12A\rfloor,\ j=\lfloor12B\rfloor`$. Then $`504\le i\le720,\ j\ge i,\ 2j\le2160-i`$. Use the intervals $`[i,i+1],[j,j+1],[2160-i-j-2,2160-i-j]`$ in twelfths of a degree; boundary angles are included. There are 35,317 such cells.

In each cell bracket all sine values by the endpoint minima and maxima (use maximum 1 if the interval contains 90 degrees). All arguments lie in $`(0,2)`$ radians. Alternating Taylor polynomials of degree 11 and 9 give lower and upper sine bounds on a rational argument rounded down at scale $`10^{12}`$. Round each Taylor term outward and include the error from the enclosing pi interval and the rounded argument using $`|\sin x-\sin y|\le|x-y|`$. Take a lower estimate on each $`C_i`$, and for the normalized weight use the lower sine divided by the upper sum of sines. Compute each cube root downward by integer bisection at scale $`10^8`$. The replay below returns the smallest cell-sum floor $`162224949/10^8`$, for $`(i,j)=(504,504)`$. Therefore $`E(T)\ge(8/27)(162224949/10^8)^3>12649/10000`$, exactly by integer multiplication. The value is a lower certificate, not an approximation to the true minimum over shapes.

## 3. The explicit strip test

The analytic map $`F(z)=(4/\pi)\operatorname{artanh}z`$ sends the unit disk to $`S`$. Set $`t=r^{2/3}`$, $`c=\cos(2\theta)`$, and use $`v=(1-t)(1+t^3c/3)`$. Its center value is 1 and it vanishes on the disk boundary. The fourth-power gradient energy in the strip acquires the conformal factor $`|F'|^{-2}=(\pi/4)^2(1-2t^3c+t^6)`$. In units of $`((2/3)r^{-1/3})^2`$ its squared disk gradient is
```math
D=(1+Xc)^2+Y^2(1-c^2),\qquad X=t^2(4t-3)/3,\quad Y=t^2(1-t).
```
The radial change of variables gives strip energy exactly $`(\pi^3/27)\int_0^1 \langle D^2(1-2t^3c+t^6)\rangle_\theta\,dt`$, where the brackets are normalized angular average. The moments are 1 for degree zero, 0 for odd degree, $`1/2,3/8`$ for degrees 2,4. The script expands and integrates the polynomial by exact arithmetic, giving $`52329313/47616660`$ for the integral, and checks the resulting bound $`<1.264`$ with $`22/7`$ in place of pi.

For admissibility, on a smaller disk of radius $`\rho<1`$ use $`v(z/\rho)`$ and extend by zero. The singularity of its derivative at the center is integrable in $`L^4`$; its zero boundary trace gives a compactly supported Sobolev test after conformal transport. Rescaling the disk integral back to radius one, the Jacobian and conformal weight are bounded near $`\rho=1`$, so energies converge by dominated convergence. Smooth the transported compact test on the strip; convergence in $`W^{1,4}`$ implies convergence at the center by the two-dimensional Sobolev embedding. Its supremum is at least the center value, which tends to 1. Thus the upper estimate applies to the infimum with the stipulated test functions. Sufficiently long width-two rectangles contain compact smooth competitors giving the same strict upper estimate. They are bounded admissible shapes.

## 4. Exact arithmetic reproduction

Run the following JavaScript with Node; all inequalities are checked with BigInt arithmetic. The output includes the number of cells and minimum scaled lower sum. Any decimal estimate printed by the region script is diagnostic only.

```js
// Rational pi enclosure via Machin, positive alternating arctangent series.
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
function add([a,b],[c,d]){let n=a*d+b*c,m=b*d,g=gcd(n,m);return [n/g,m/g]}
function scale([a,b],c){return [a*c,b]}
function less([a,b],[c,d]){return a*d<b*c}
function atan(b,k){let v=[0n,1n];for(let i=0;i<k;i++)v=add(v,[i%2?-1n:1n,BigInt(2*i+1)*b**BigInt(2*i+1)]);return v}
const piLower=add(scale(atan(5n,24),16n),scale(atan(239n,7),-4n)),
      piUpper=add(scale(atan(5n,25),16n),scale(atan(239n,6),-4n));
if(!less([3141592653589n,10n**12n],piLower)||!less(piUpper,[3141592653590n,10n**12n])||!less(piUpper,[22n,7n]))throw Error("pi");
// Expand (9D)^2(1-2t^3c+t^6), then moments scaled by 8.
function poly(rows){let p=new Map();for(let [i,j,n] of rows)addterm(p,i,j,BigInt(n));return p}
function addterm(p,i,j,n){let key=i+","+j;p.set(key,(p.get(key)||0n)+n)}
function mul(a,b){let p=new Map();for(let [u,n] of a)for(let [v,m] of b){let [i,j]=u.split(",").map(Number),[k,l]=v.split(",").map(Number);addterm(p,i+k,j+l,n*m)}return p}
let d9=poly([[0,0,9],[2,1,-18],[3,1,24],[4,2,9],[5,2,-24],[6,2,16],[4,0,9],[5,0,-18],[6,0,9],[4,2,-9],[5,2,18],[6,2,-9]]);
let P=mul(mul(d9,d9),poly([[0,0,1],[3,1,-2],[6,0,1]])),exact=[0n,1n];
for(let [key,v] of P){let [i,j]=key.split(",").map(Number);let moment=[8n,0n,4n,0n,3n,0n][j];exact=add(exact,[v*moment,648n*BigInt(i+1)])}
if(exact[0]!==52329313n||exact[1]!==47616660n||!(22n**3n*exact[0]*1000n<1264n*7n**3n*27n*exact[1]))throw Error("strip");
const S=10n**12n,K=10n**8n,PL=3141592653589n,PU=PL+1n;
const ceil=(a,b)=>(a+b-1n)/b;
function test(m,g){
const sd=BigInt(180*g),sin=new Map();
function at(n){if(sin.has(n))return sin.get(n);
let x=BigInt(n)*PL/sd,L=0n,U=0n,f=1n;
for(let j=1;j<=11;j+=2){
if(j>1) f*=BigInt(j*(j-1));
let a=x**BigInt(j),b=S**BigInt(j-1)*f;
if(j%4===1){L+=a/b;U+=ceil(a,b)}else{L-=ceil(a,b);if(j<11)U-=a/b}
}
const err=ceil(BigInt(n)*(PU-PL),sd)+1n; L-=err; U+=err;
let v=[L,U];sin.set(n,v);return v;}
function sinrange(n,h){let [a,b]=at(n),[c,d]=at(h);return [a<c?a:c, n<=90*g && 90*g<=h?S:(b>d?b:d)];}
let count=0,best=10n*K,atIJ;
for (let i=m*g;i<=60*g;i++)for(let j=i;2*j<=180*g-i;j++){
const l=[i,j,180*g-i-j-2],h=[i+1,j+1,180*g-i-j],bounds=l.map((v,k)=>sinrange(v,h[k])),U=bounds.reduce((s,p)=>s+p[1],0n);
let z=0n;
for(let k=0;k<3;k++){
let c=(PL+PL*BigInt(l[k])/sd+bounds[(k+1)%3][0]+bounds[(k+2)%3][0])/4n;
let A=c*bounds[k][0]**2n*K**3n,B=S*U**2n;
let lo=0n,hi=2n*K;while(hi-lo>1n){let md=(lo+hi)/2n;if(md**3n*B<=A)lo=md;else hi=md}
z+=lo;
}
if(z<best){best=z;atIJ=[i,j]};count++;
}
return [m,g,count,String(best),atIJ,8/27*(Number(best)/Number(K))**3,8n*best**3n*1000n>1264n*27n*K**3n]
}
const r=test(42,12);
if(r[2]!==35317||r[3]!=="162224949"||!r[6]) throw Error(String(r));
if(8n*162224949n**3n*10000n<=12649n*27n*10n**24n) throw Error("1.2649");

console.log('Certificates passed:',r.slice(0,5).join(' '));
```

## References and scope

- [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md); L. Brasco, [On principal frequencies and inradius in convex sets](https://doi.org/10.6092/issn.2240-2829/8945), open sharp-constant question.
- [AIM #265](https://github.com/MColbrook/AIM/pull/265) gives the complementary fixed-exponent length cutoff, not used as a premise here. The present work proves an angle region exclusion and supplies a compact trial benchmark; it does not exclude all triangles or determine the sharp value. Standard conformal changes and ray estimates are not novelty claims.

AI-assisted proof with exact integer reproduction, not human review or Lean verification. No catalogue-status changes proposed.
