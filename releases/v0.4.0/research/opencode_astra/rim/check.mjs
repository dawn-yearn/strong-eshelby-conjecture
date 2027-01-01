// Independent Cartesian verification, Node.js, no dependencies. Read only the
// defining coefficient lists. No ellipsoid parametrization or saved jet data.
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';

const url = new URL('../../20270101_principal/ideal/quartic.json', import.meta.url);
const [Q, R] = JSON.parse(readFileSync(url, 'utf8'));
const array = (n, fn) => Array.from({length:n}, (_, i) => fn(i));
const flip = i => i < 5 ? 4-i : 16-i;
const wt = i => i < 5 ? i-2 : i-8;
for (const [m,P] of [Q,R].entries()) {
    console.log('weight', m, 'terms', P.length);
    assert.equal(P.length,[80,99][m]);
    for (const [I,coeff] of P) {
        assert.equal(I.length,4);
        assert(I.every(i=>0<=i && i<12));
        assert.equal(I.reduce((s,i)=>s+wt(i),0),m);
        assert.equal(coeff.length,3);
        assert(coeff.every(Number.isSafeInteger));
        if (!m) {
            const k=I.map(flip).sort((a,b)=>a-b).join();
            assert(Q.some(([J,d])=>J.join()===k && coeff.map(v=>-v).join()===d.join()));
        }
    }
}

// Sparse integer polynomials modulo z^2=1-t^2. Keys store z,t,a,b,f,c and
// a final tag 0,L,M,H,T. Only terms linear in the tagged variables are needed;
// abort on products of two such terms or exponent carries. Coefficients BigInt.
const stride=[1,2,128,2048,32768,524288,8388608], tag=stride.at(-1);
const exp=(i,j)=>Math.floor(i/stride[j]) % [2,64,16,16,16,16,5][j];
const mon=i=>new Map([[i,1n]]);
const poly=p=>typeof p==='number'?new Map(p?[[0,BigInt(p)]]:[]):p;
const [z,t,a,b,f,c,L,M,H,T]=[...stride,2*tag,3*tag,4*tag].map(mon);
function acc(A,i,v) {
    const r=(A.get(i)||0n)+v;
    if (r) A.set(i,r); else A.delete(i);
}
function sum(...ps) {
    const A=new Map;
    for (const p of ps) for (const [i,x] of poly(p)) acc(A,i,x);
    return A;
}
function mul(...ps) {
    return ps.map(poly).reduce((A,B)=>{
        const C=new Map;
        for (const [i,x] of A) for (const [j,y] of B) {
            assert(i<tag || j<tag);
            assert(exp(i,1)+exp(j,1)+(i%2 && j%2 ? 2:0)<64);
            for(let l=2;l<6;l++) assert(exp(i,l)+exp(j,l)<16);
            const h=x*y;
            if (i%2 && j%2) {
                acc(C,i+j-2,h);
                acc(C,i+j+2,-h);
            } else acc(C,i+j,h);
        }
        return C;
    },mon(0));
}
function div(A,n) {
    const C=new Map;
    for(const [i,x] of A) {
        assert.equal(x%BigInt(n),0n);
        C.set(i,x/BigInt(n));
    }
    return C;
}
const eq=(p,q=0)=>assert.equal(sum(p,mul(-1,q)).size,0);
const part=(p,test)=>new Map([...p].filter(([i])=>test(...array(7,j=>exp(i,j)))));
function format(p) {
    return [...p].map(([i,v])=>String(v)+array(6,j=>{
        const u=exp(i,j);
        return u?'ztabfc'[j]+(u===1?'':'^'+u):'';
    }).join('')).join(' ') || '0';
}

// Binary forms stored by coefficients of x^(d-j) w^j with y=(x, i w).
const scale=(p,...q)=>p.map(a=>mul(a,...q));
const plus=(...ps)=>ps[0].map((_,i)=>sum(...ps.map(p=>p[i])));
const prod=(...ps)=>ps.reduce((p,q)=>array(p.length+q.length-1,
    i=>sum(...p.map((x,j)=>mul(x,q[i-j]||0)))),[1]);
const S=[a,mul(-2,f),mul(-1,b)], C=[L,mul(-3,M),mul(-3,H),T];
const tr=sum(a,b), k=sum(mul(2,c),mul(-1,t,t));
const v=[mul(-1,z),0], u=[a,mul(-1,f)], d=[f,b];
const Sv=scale(u,-1,z), Cv=scale([L,mul(-2,M),mul(-1,H)],-1,z);
const sy=plus(prod(u,u),scale(prod(d,d),-1)), J=plus(Cv,scale(sy,-2,t));

// Input: contractions with zero and one normal. Recover higher normal
// contractions by zero trace in Cartesian coordinates, Lap_y = d_xx - d_ww.
function harmonic(p,q) {
    const arr=[p,q];
    for (const A of arr) {
        const n=A.length-1;
        if (n>=2) arr.push(array(n-1,i=>div(sum(mul((i+2)*(i+1),A[i+2]),
            mul(-(n-i)*(n-i-1),A[i])),n*(n-1))));
    }
    return arr;
}
const V2=harmonic(scale(S,t),Sv);
const V3=harmonic(plus(scale(C,t),scale(prod(S,Sv),3)),plus(J,scale(S,-1,t,tr)));
const W3=harmonic(scale(prod(v,S),3,t),plus(scale(prod(v,Sv),2),scale(S,k)));
const W4=harmonic(
    plus(scale(prod(v,C),4,t),scale(prod(v,S,Sv),12),scale(prod(S,S),6,sum(c,mul(-1,t,t)))),
    plus(scale(prod(v,J),3),scale(prod(S,Sv),-3,t),scale(C,k),scale(prod(S,W3[2]),3)));

// In the normal frame r e + s h_sign has coordinates
// (q,x,w)=(t r + z s, -z r + t s, sign s). Polarize by coefficient extraction.
const fac=[1,1,2,6,24], bin=(n,i)=>fac[n]/fac[i]/fac[n-i];
function spin(A) {
    const n=A.length-1;
    return array(2*n+1,idx=>{
        const m=Math.abs(idx-n), sg=idx<n?-1:1, val=[];
        for (let r=0;r<=n;r++) for(let j=0;j<=n-r;j++) {
            const U=prod(...Array(r).fill([t,z]),...Array(n-r-j).fill([mul(-1,z),t]),
                ...Array(j).fill([0,sg]));
            val.push(mul(bin(n,r),A[r][j],U[m]));
        }
        return div(sum(...val),bin(n,m));
    });
}
const U=scale(spin(V2),-1).concat(spin(W3));
const Y=scale(spin(V3.slice(1)),-1).concat(plus(spin(W4.slice(1)),scale(spin(V3),-1,t)));
function check(P) {
    const g=U.map(()=>new Map);
    for(const [I,[r,s,w]] of P) {
        const h=sum(r,mul(s,c),mul(w,c,c));
        I.forEach((i,j)=>{
            g[i]=sum(g[i],mul(h,...I.filter((_,l)=>l!==j).map(a=>U[a])));
        });
    }
    const dot=p=>sum(...g.map((a,i)=>mul(a,p[i])));
    eq(dot(U)); // Euler: 4 times the value
    const der=dot(Y);
    const [constant,l,m,h,u]=array(5,j=>new Map([...der].filter(([i])=>Math.floor(i/tag)===j)
        .map(([i,v])=>[i%tag,v])));
    eq(constant);
    eq(sum(mul(3,a,l),mul(2,f,m),mul(b,h)));
    eq(sum(mul(a,m),mul(-2,f,h),mul(3,b,u)));
    return [l,m,h,u];
}
const q=check(Q), r=check(R), even=plus(r,check(R.map(([I,c])=>[I.map(flip),c])));
console.log('value, constant term and both kernel directions vanish for all three rows');
// Sum after specializing: distinct monomials may coalesce at z=1 or t=+/-1.
function specialize(p,atPole=0) {
    const out=new Map;
    for(const [i,v] of p) {
        const Z=exp(i,0), T=exp(i,1);
        if(atPole ? !Z : !T) acc(out,i-Z-2*T,atPole===-1 && T%2 ? -v : v);
    }
    return out;
}
const rim=p=>specialize(p);
const atZero=(p,deg)=>part(p,(_,t,a,b,f,c)=>!c && t<=deg);
for (const row of [q,r,even]) {
    console.log('row lengths',row.map(p=>p.size));
    console.log('rim H,T',row.slice(2).map(p=>format(rim(p))));
    console.log('c=0 through t^5 H,T',row.slice(2).map(p=>format(atZero(p,5))));
}
eq(rim(q[2])); eq(rim(q[3]),mul(-576,a,a,a,c,c));
eq(rim(even[2]),mul(-1152,a,a,a,c,sum(1,c))); eq(rim(even[3]));
for (const s of [-1,1]) for (const p of q) eq(specialize(p,s));
console.log('Q0 normal derivative vanishes at both vertical normal directions');
const a2t4=mul(a,a,t,t,t,t);
eq(atZero(q[2],5),mul(-1152,z,a2t4,f));
eq(atZero(q[3],5),mul(-192,z,a2t4,a));
eq(atZero(even[2],5),sum(mul(-1152,t,t,a,a,a),mul(a2t4,sum(mul(1152,a),mul(-768,b)))));
eq(atZero(even[3],5),mul(-1920,a2t4,f));
for (const p of q) eq(atZero(p,3));
for (const p of even) eq(atZero(p,1));
console.log('c=0 full rows divisible by t^4, t^2; complementary columns checked through t^5');
const D=sum(mul(q[2],even[3]),mul(-1,q[3],even[2]));
assert.equal(D.size,227);
eq(rim(D),mul(-663552,a,a,a,a,a,a,c,c,c,sum(1,c)));
eq(atZero(D,7),mul(-221184,z,a,a,a,a,a,a,t,t,t,t,t,t));
eq(atZero(D,8),sum(atZero(D,7),mul(z,a2t4,a2t4,
    sum(mul(1622016,f,f),mul(-1253376,a,a),mul(-1179648,a,b)))));
console.log('determinant',D.size,'terms; rim',format(rim(D)));
console.log('c=0 through t^8',format(atZero(D,8)));
console.log('PASS');
