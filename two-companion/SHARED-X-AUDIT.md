# Independent audit and companion-free test cases for a shared X supporter

Source: the earlier companion-assumption proof. Checked 2026-12-16. Verdict: **PASS as stated**. Stronger proof in [SHARED-X.md](SHARED-X.md).

The zero-row normalization, max–min cut tie break and triple caps work with weak valuations, including ties and zero-valued deletions. Global inclusion-minimality is essential. Every small pair must have a single common supporter for *all* choices of the two supporting rows. A charge inside an offending four-set and a minimal charge on the opposite three-set omit one label, forcing support by r alone. The four-set itself can also have another supporter; it need not be minimal.

The source proof's r ≠ A, only D high fallback is unreachable because A(Q) ≤ 1, and the source companion assumption already yields A(P) ≥ ρ_A(Q). This redundancy is harmless. More importantly, the menu in r = A applies regardless of which X row equals r, eliminating the need for companions entirely. The proof does not assume a positive margin, strict rankings, a unique cut, or a unique favored menu choice. None of these arguments automatically applies if D is the common supporter.

## Verified regression instances

Rows list residuals 1–8, then x,y. Let W = {1,2,3,4,5}, V = {6,7,8}, Q = {1,2,3,4}, P = {5,y}. For every ordinary or menu fixture r is row A, with residuals (34,34,34,11,7,40,40,40) and x,y values (100,0). For the other-X-high fixture r is instead B, with the same r values. The nominal D row has x,y values (0,100). A, B and C all assign zero to y, and in each fixture except the separate zero-row replay, *no* X row reaches its favorite with y plus even the best pair of residuals. The r-values of W,V equal 120, so this feasible cut already reaches half of the residual total on both sides. All six checks passed. The outputs list own value / largest rival trim in row order A,B,C,D:

- Ordinary: 120/113, 0/0, 100/0, 100/0.
- Ordinary with C identically zero: 120/113, 0/0, 0/0, 100/0.
- Other X high: 105/30, 120/102, 100/0, 100/0.
- D high, B chooses P: 120/102, 1/0, 100/0, 104/100.
- D high, B chooses Q: 120/102, 1/0, 100/0, 100/78.
- D high, B chooses V: 113/80, 1/0, 100/0, 100/78.

This dependency-free JavaScript enumerates globally minimal charges, checks every small pair, verifies optimality over every admissible cut with its tie break and recomputes EFX₀ by trying every deletion on original rows. It tests the five dispatches, not arbitrary instances exhaustively.

```js
const bits=s=>{const out=[];while(s){out.push(s&-s);s^=s&-s}return out}, ix=b=>31-Math.clz32(b);
const N=255,x=256,y=512, W=31,V=N^W,Q=15,P=16|y;
const ternary=[34,34,34,11,7,40,40,40], high=[26,26,26,26,0,0,0,0], mild=[30,30,30,15,15,15,15,15], zero=Array(8).fill(0);
function trial(tag,r,rows,allocation){
 const val=(i,s)=>bits(s).reduce((a,b)=>a+rows[i][ix(b)],0),
 cap=i=>Math.max(...rows[i]),
 charges=s=>[0,1,2,3].filter(i=>val(i,s)>cap(i)),
 minT=[];
 for(let s=1;s<=N;++s)if(charges(s).length&&bits(s).every(b=>!charges(s^b).length))minT.push(s);
 function ok(b,why){if(!b)throw Error(tag+': '+why)}
 for(let i=0;i<4;++i)ok(cap(i)===val(i,i===3?y:x),'favorite');
 for(let p of bits(N))for(let q of bits(N^p)){
  for(let i=0;i<4;++i)ok(val(i,p|q)<=cap(i),'pair cap');
  if(!tag.includes('zero'))for(let i=0;i<3;++i)ok(val(i,y|p|q)<cap(i),'accidental companion');
 }
 let seen=false;
 for(const a of minT)for(const b of minT)if(!(a&b)&&(a|b)!==N) {
  ok(charges(a).every(i=>charges(b).every(j=>i===j)),'small pair');
  if(charges(a).includes(r))seen=true;
 }
 ok(seen,'shared r');
 const contains=s=>minT.some(t=>(t&s)===t&&charges(t).includes(r));
 function score(s){const t=N^s,l=val(r,s),h=val(r,t);
 return 10*Math.min(l,h)+Math.min(l<=h?bits(s).length:9,h<=l?bits(t).length:9)}
 ok(contains(W)&&contains(V),'prescribed cut');
 for(let s=1;s<N;++s)if(contains(s)&&contains(N^s))ok(score(s)<=score(W),'optimal cut');
 ok(allocation.includes(x)&&allocation.reduce((a,b)=>a|b,0)===1023&&allocation.reduce((a,b)=>a+b,0)===1023,'partition');
 const result=[];
 for(let i=0;i<4;++i){
   let mx=0;
   for(let j=0;j<4;++j)if(i!==j)for(let bit of bits(allocation[j]))mx=Math.max(mx,val(i,allocation[j]^bit));
   ok(mx<=val(i,allocation[i]),'EFX');
   result.push([val(i,allocation[i]),mx]);
 }
 const highRows=[0,1,2,3].filter(i=>i!==r&&val(i,Q)>cap(i));
 const Bmenu=[V,Q,P].map(s=>val(1,s));
 if(tag.startsWith('B takes')){
    ok(highRows.includes(3),'D high');
    ok(val(1,allocation[1])===Math.max(...Bmenu),'not favorite');
 }else if(tag.startsWith('ordinary')){
    for(const h of [W,V])for(const u of bits(h))for(let i=0;i<4;++i)if(i!==r)ok(val(i,h^u)<=cap(i),'unexpected high');
 }else ok(highRows.includes(0),'X high');
 console.log({tag,result,highRows,Bmenu});
}
const X=(a=zero,Y=0)=>[...a,100,Y], D=(a=zero)=>[...a,0,100], b=(k)=>[...zero,100,0].map((v,i)=>i===k?1:v);
trial('ordinary',0,[X(ternary),X(),X(),D()],[V,W,x,y]);
trial('ordinary_zero',0,[X(ternary),X(),Array(10).fill(0),D()],[V,W,x,y]);
trial('other X high',1,[X(mild),X(ternary),X(),D()],[Q,V,x,P]);
trial('B takes P',0,[X(ternary),b(4),X(),D(high)],[V,P,x,Q]);
trial('B takes Q',0,[X(ternary),b(0),X(),D(high)],[V,Q,x,P]);
trial('B takes V',0,[X(ternary),b(5),X(),D(high)],[Q,V,x,P]);
```
