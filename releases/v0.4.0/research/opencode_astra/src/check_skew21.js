// Exact coefficient certificate for SKEW_NESTED.md. No packages or file I/O.
// Run with node check_skew21.js, or in a JS runtime with BigInt.
const table = [ // 1000 times (upper weight, beta, h, r0)
  [0,340,100,350], [400,295,130,340], [600,245,100,295],
  [700,226,130,310], [800,200,190,367], [900,160,150,420],
  [1000,150,130,420]
];
const S = 1000n;

// d,B,H,R are scaled by S. Polynomial arguments a,b,t,z are unscaled.
function val(a,b,d,B,H,R,z) {
  const c=S-d, A=1n+a*z, F=1n+b*z, W=R*(b-a)**2n;
  const X=20n*S*b*(S+B*a-H)+2n*R*(b-a)*d*a;
  const Y=20n*S*a*(S+B*b-H)-2n*R*(b-a)*c*b;
  const g=2n*H*(c*b+d*a)*A*F+6n*c*(B*a-H)*b*F+6n*d*(B*b-H)*a*A;
  const det=400n*S**4n*a*b*A*F-c*d*W*W;
  return 999n*20n*S*g*det
    -1000n*A*F*(20n*S*S*(c*a*F*X*X+d*b*A*Y*Y)+2n*c*d*W*X*Y);
}

const ns=[7,7,7,4], strides=[1,8,64,512], size=2560;
// Replace value samples at integers 0,...,n along coordinate k with
// coefficients of n! (m+s*x)^n f((l+r*x)/(m+s*x)). The other axes
// are independent. m or s can be zero (projective endpoint).
function transform(x,k,[l,m],[r,s]) {
  const step=strides[k], n=ns[k], out=Array(size).fill(0n);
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
    for (let base=0;base<size;base++) if (Math.floor(base/step)%(n+1)===0) {
      const f=c*x[base+i*step];
      for (let j=0;j<=n;j++) out[base+j*step]+=f*p[j];
    }
  }
  return out;
}

function grid(i) {
  let x=Array.from({length:size},(_,j)=>{
    const [a,b,t,z]=ns.map((n,k)=>BigInt(Math.floor(j/strides[k])%(n+1)));
    const data=table[i].map((v,k)=>BigInt(v)+t*BigInt(table[i+1][k]-v));
    return val(a,b,...data,z);
  });
  for (let k=0;k<3;k++) {
    x=transform(x,k,[[1,1],[3,1],[0,1]][k],[[3,1],[21,1],[1,1]][k]);
  }
  return x;
}

function certify() {
  const zs=[[0,1],[1,3],[1,2],[1,1],[1,0]], minima=[];
  for (let i=0;i<table.length-1;i++) {
    const x=grid(i);
    minima.push(zs.slice(1).map((u,j)=>{
      const y=transform(x,3,zs[j],u);
      const min=y.reduce((v,w)=>v<w?v:w);
      if (min<=0n) throw Error(`nonpositive coefficient, cell ${i},${j}`);
      return min;
    }));
  }
  return {positive: minima.length*(zs.length-1)*size,
          minimum: minima.flat().reduce((v,w)=>v<w?v:w).toString()};
}
console.log(certify());
