// Standalone differential check. Input rows are [x,y,residual...] in integer units.
// Positive rows have common favorite H; zero rows are normalized only for constructing, never for checking, allocations.
const totals={inputs:0,eligible:0,chargedPair:0,fullPair:0,zero:0,noOne:0,tiedTop:0,cuts:0,allocations:0,branches:{},n:{}};
let seed=0x6141;function r(b){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed*b/4294967296)}
const bits=s=>{const out=[];while(s){out.push(s&-s);s^=s&-s}return out};
const idx=b=>31-Math.clz32(b);
function check(rows,H,allCuts=false){
 const n=rows[0].length-2, N=(1<<n)-1,x=1<<n,y=2<<n;
 ++totals.inputs;
 const v=rows.map((a,i)=>a[i===3?1:0]===H?a:[i===3?0:H,i===3||i===0?H:0,...a.slice(2)]);
 const [a1,a2]=v[0].slice(2).sort((a,b)=>a-b);
 if(v[0][1]+a1+a2<H)return;
 const sums=v.map(row=>{const a=new Int32Array(N+1);for(let s=1;s<=N;++s)a[s]=a[s&(s-1)]+row[2+idx(s&-s)];return a});
 const [A,B,C,D]=sums;
 const charged=s=>Math.max(A[s],B[s],C[s],D[s])>H;
 const minimal=[]; let cp=false,fp=false;
 for(let s=1;s<=N;++s)if(charged(s)){
   if(charged(N^s)){
     if(bits(N^s).some(t=>charged(N^s^t)))return;
     fp=true;
   }
   if(bits(s).every(t=>!charged(s^t))){minimal.push(s);if(bits(s).length===2)cp=true}
 }
 ++totals.eligible;totals.chargedPair+=+cp;totals.fullPair+=+fp;
 totals.zero+=+rows.some(a=>a.every(t=>t===0));totals.tiedTop+=+rows.some(a=>a.filter(t=>t===H).length>1);
 totals.noOne+=+v.slice(0,3).every(a=>a[1]+Math.min(...a.slice(2))<H);
 totals.n[n]=(totals.n[n]||0)+1;
 function test(bundle,branch){
  ++totals.allocations;
  totals.branches[branch]=(totals.branches[branch]||0)+1;
  if(!bundle.includes(x)||bundle.some((s,i)=>s===0||bundle.slice(0,i).some(t=>t&s))||bundle.reduce((a,b)=>a|b,0)!==(N|x|y))throw Error('partition failure');
  // Replay EFX independently on the original rows; delete each label in turn, even zero-valued ones.
  for(let i=0;i<4;++i){
    const worth=s=>bits(s).reduce((sum,b)=>sum+rows[i][b===x?0:b===y?1:idx(b)+2],0);
    const own=worth(bundle[i]);
    for(let j=0;j<4;++j)if(i!==j)for(const b of bits(bundle[j]))if(own<worth(bundle[j]^b))throw Error(JSON.stringify({rows,bundle,i,j,b,branch}));
  }
 }
 const w=s=>Math.max(B[s],C[s]);
 let best=-1,siz=-1,cuts=[];
 for(let L=1;L<N;L+=2){
   const R=N^L,lo=Math.min(w(L),w(R)),sz=Math.min(w(L)===lo?bits(L).length:n,w(R)===lo?bits(R).length:n);
   if(lo>best||lo===best&&sz>siz){best=lo;siz=sz;cuts=[]}
   if(lo===best&&sz===siz)cuts.push([L,R]);
 }
 if(!allCuts)cuts=[cuts[r(cuts.length)]];
 const trim=(row,s)=>Math.max(...bits(s).map(t=>row[s^t]));
 for(const [L,R] of cuts){
  ++totals.cuts;
  for(const [Y,Z] of [[L,R],[R,L]])if(bits(Y).some(p=>w(Y^p)>w(Z)||w(Y^p)>H))throw Error('cut failure');
  const high=[L,R].filter(s=>trim(A,s)>H||trim(D,s)>H);
  if(!high.length){
   let found=false;
   for(const [Y,Z] of [[L,R],[R,L]])if(B[Y]>=trim(B,Z)&&C[Z]>=trim(C,Y)){test([x,Y,Z,y],'ordinary');found=true}
   if(!found)throw Error('matching failure');continue;
  }
  for(const Y of high)for(const T of minimal)if((Y&T)===T&&T!==Y){
   const U=N^T,Z=N^Y,M=trim(A,U);
   if(bits(U).length<2||sums.some(row=>trim(row,U)>H||trim(row,T)>H))throw Error('cap failure');
   for(const j of [1,2])if(sums[j][Z]===w(Z)){
    if(sums[j][U]<sums[j][T])throw Error('envelope failure');
    const f=(a,d,c)=>test([a,j===1?U:x,j===2?U:x,d],c);
    if(A[T]>H)f(T,y,'A_strict');
    else if(A[T]>=M)f(T,y,'A_covers_U');
    else if(v[0][1]>=M)f(y,T,'A_takes_y');
    else for(const p of bits(U))if(A[U^p]===M){
      const Q=U^p,fav=Math.max(B[T],B[Q],v[1][1]+B[p]);
      if(B[T]===fav)test([Q,T,x,y|p],'menu_B_T');
      if(B[Q]===fav)test([y|p,Q,x,T],'menu_B_Q');
      if(v[1][1]+B[p]===fav)test([Q,y|p,x,T],'menu_B_yp');
    }
   }
  }
 }
}
for(let n=2;n<=4;++n)for(let m=0;m<(1<<(4*n+1));++m){
 const rows=Array.from({length:4},(_,i)=>[i===3?0:1,i===3?1:i===0?m&1:0,...Array.from({length:n},(_,k)=>m>>>(1+i*n+k)&1)]);
 check(rows,1,true);
}
for(let n=2;n<=12;++n)for(let t=0;t<2400;++t){
 const H=100, cap=Math.max(4,Math.ceil(145/n)), mode=r(7);
 const rows=Array.from({length:4},(_,i)=>{
   if(!r(12))return Array(n+2).fill(0);
   const base=Array.from({length:n},()=>r(cap+1));
   const oy=r(3)?100:r(101);
   if(mode===1&&i===0||mode===2&&i===3||mode===3&&i===1){base[0]=51;base[1]=51}
   if(mode===4)base.fill(Math.min(100,Math.floor(200/n)));
   if(mode===5)for(let k=0;k<n;++k)base[k]=r(3)*50;
   return [i===3?r(101):100,i===3?100:i===0&&mode===6?Math.max(0,100-base.slice().sort((a,b)=>a-b).slice(0,2).reduce((a,b)=>a+b,0)):oy,...base];
 });
 check(rows,H,n<6);
}
// This family forces the final menu and permits ties in B's choice.
for(let n=5;n<=10;++n)for(let t=0;t<120;++t){
 const v=Math.floor(100/(n-3)),vB=r(v+1),vC=r(v+1),base=(a,b,c)=>[a,b,...Array(n).fill(c)];
 const rows=[base(100,100-2*v,v),base(100,r(101),vB),base(100,1,vC),[0,100,51,51,...Array(n-2).fill(0)]];
 if(t%3===0)rows[1][2]=rows[1][3]=Math.min(50,Math.floor((n-3)*vB/2));
 check(rows,100,n<8);
}
check([[100,60,...Array(8).fill(20)],[100,1,...Array(8).fill(20)],[100,1,...Array(8).fill(20)],[0,100,51,51,...Array(6).fill(1)]],100,true);
console.log(JSON.stringify(totals));
