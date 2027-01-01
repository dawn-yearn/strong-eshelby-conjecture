// SWITCH27.md. Exact arithmetic, no dependencies, no input files.
// Rows are 1000 times (upper weight d, initial beta, h, r0, jump size).
const rows = [
  [0,350,30,300,10],     [300,288,15,320,50], [500,256,15,310,66],
  [600,244,30,337,72],   [700,231,32,346,81], [750,222,48,369,85],
  [800,212,90,400,84],   [850,201,130,438,81],[900,170,160,530,68],
  [1000,136,110,550,50]
].map(row=>row.map(BigInt));
const S=1000n, K=26n;

function auxiliary(i) {
  const m=rows[i], n=rows[i+1];
  for (const [d,B,h,r,l] of [m,n]) {
    if (h<=0n || B-h<2n || l<0n || B<=l || r<0n) throw Error('row');
  }
  // Each segment is on just one side of 1/2.
  if (2n*m[0]<S && 2n*n[0]>S) throw Error('missing split');
  const d=2n*n[0]<=S?n[0]:m[0], r=m[3]>n[3]?m[3]:n[3];
  if (10n*K*K*r*r*d*(S-d)>=9n*27n*S**4n) throw Error('metric');
  for (const a of [1n,7n]) for (const b of [7n,27n]) {
    const A=(a+5n)**2n, F=(b+5n)**2n;
    // S^2 A F times (w_5/6 - 1/200000), bilinear interpolation.
    function w([d],[,B,h,,l]) {
      const f=x=>x*B-h-l*(x+5n);
      return (S-d)*f(a)*F+d*f(b)*A-5n*A*F;
    }
    if (w(m,m)<=0n || w(n,n)<=0n || w(m,n)+w(n,m)<=0n) throw Error('weight');
  }
}

// Polynomial evaluation at integer arguments, including formal nodes with a*b=0.
function val(a,b,[d,B,h,R,l],z,early) {
  const v=early?0n:1n-5n*z, m=B-l*v, c=S-d, A=1n+a*z, F=1n+b*z;
  const W=R*(b-a)**2n;
  const X=K*S*b*(S+m*a-h)+2n*R*(b-a)*d*a;
  const Y=K*S*a*(S+m*b-h)-2n*R*(b-a)*c*b;
  const g=2n*h*(c*b+d*a)*A*F+6n*c*(m*a-h)*b*F+6n*d*(m*b-h)*a*A;
  const det=K*K*S**4n*a*b*A*F-c*d*W*W;
  return K*S*(999n*g-5000n*l*l*v*a*b*A*F)*det
    -1000n*A*F*(K*S*S*(c*a*F*X*X+d*b*A*Y*Y)+2n*c*d*W*X*Y);
}

// Apply factorial-scaled Lagrange interpolation with a fractional-linear
// substitution on the kth axis. Grid indices are a+8*b+64*t+512*z.
const stride=[1,8,64,512];
function transform(x,k,[l,m],[r,s],ns) {
  const step=stride[k], n=ns[k], out=Array(x.length).fill(0n);
  for (let i=0;i<=n;i++) {
    let p=[1n], c=1n;
    for (let j=0;j<=n;j++) if (j!==i) {
      const v=Array(p.length+1).fill(0n);
      for (let t=0;t<p.length;t++) {
        v[t]+=p[t]*BigInt(l-j*m);
        v[t+1]+=p[t]*BigInt(r-j*s);
      }
      p=v;
    }
    for (let j=1;j<=i;j++) c=c*BigInt(n+1-j)/BigInt(j);
    if ((n-i)%2) c=-c;
    for (let base=0;base<x.length;base++) if (Math.floor(base/step)%(n+1)===0) {
      const f=c*x[base+i*step];
      for (let j=0;j<=n;j++) out[base+j*step]+=f*p[j];
    }
  }
  return out;
}

function certify() {
  let minimum=null, positive=0;
  for (let i=0;i<rows.length-1;i++) {
    auxiliary(i);
    for (const early of [false,true]) {
      const ns=[7,7,7,early?4:5];
      let x=Array.from({length:512*(ns[3]+1)},(_,j)=>{
        const [a,b,t,z]=ns.map((n,k)=>BigInt(Math.floor(j/stride[k])%(n+1)));
        const row=rows[i].map((v,k)=>v+t*(rows[i+1][k]-v));
        return val(a,b,row,z,early);
      });
      for (let k=0;k<3;k++) {
        x=transform(x,k,[[1,1],[7,1],[0,1]][k],[[7,1],[27,1],[1,1]][k],ns);
      }
      const zs=early?[[1,5],[1,3],[1,2],[2,3],[1,1],[1,0]]
                    :[[0,1],[1,40],[1,12],[1,8],[1,6],[1,5]];
      for (let j=1;j<zs.length;j++) {
        const y=transform(x,3,zs[j-1],zs[j],ns);
        const m=y.reduce((u,v)=>u<v?u:v);
        if (m<=0n) throw Error(`nonpositive: segment ${i}, early ${early}, cell ${j}`);
        if (minimum===null || m<minimum) minimum=m;
        positive+=y.length;
      }
    }
  }
  return {positive, minimum:minimum.toString()};
}
console.log(certify());
