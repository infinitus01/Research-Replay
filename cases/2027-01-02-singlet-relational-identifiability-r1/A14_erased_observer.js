"use strict";
function main(){
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
const inverse=p=>p.map((_,i)=>p.indexOf(i));
const compose=(a,b)=>b.map(i=>a[i]);
const W=[];
for(const p of perms)for(const q of perms)W.push({p,q,r:compose(q,inverse(p))});
const ref=W.find(w=>eq(w.p,[1,2,0])&&eq(w.q,[2,1,0]));
const mapCases=[
 ["none",()=>true],
 ["B native A->B",w=>eq(w.p,ref.p)],
 ["B native + C mirror of B",w=>eq(w.p,ref.p)],
 ["B-C interchart link only",w=>eq(w.r,ref.r)],
 ["B native + B-C interchart link",w=>eq(w.p,ref.p)&&eq(w.r,ref.r)],
 ["B native + independent C native",w=>eq(w.p,ref.p)&&eq(w.q,ref.q)],
 ["all three and consistent",w=>eq(w.p,ref.p)&&eq(w.q,ref.q)&&eq(w.r,ref.r)],
 ["all three with incompatible loop",w=>eq(w.p,ref.p)&&eq(w.q,ref.q)&&eq(w.r,perms.find(r=>!eq(r,ref.r)))]
];
let consistent=0,invalid=0;
for(const p of perms)for(const q of perms)for(const r of perms){eq(r,compose(q,inverse(p)))?consistent++:invalid++}
const mappings=mapCases.map(([name,f])=>{
 const a=W.filter(f),g=new Set(a.map(w=>JSON.stringify(w.r)));
 return {name,labeled:a.length,gaugeClasses:g.size,status:a.length===0?"CONTRADICTION":g.size===1?(a.length===1?"EXACT":"GAUGE_ONLY"):"UNKNOWN"};
});
const statuses=["silent / consent absent","explicit refusal","explicit consent"];
const H=[];
for(let current=0;current<2;current++)
for(let b0=0;b0<3;b0++)for(let b1=0;b1<3;b1++)
for(let c0=0;c0<3;c0++)for(let c1=0;c1<3;c1++)
for(let m0=0;m0<2;m0++)for(let m1=0;m1<2;m1++)
 H.push({current,B:[b0,b1],C:[c0,c1],private:[m0,m1]});
const target={current:0,B:[2,1],C:[1,2],private:[1,0]};
const record=(origin,role,status,display=origin,lineage=origin+":"+role)=>({type:"history",origin,role,status,display,lineage});
const binding=(origin,role,status=2,display=origin,lineage=origin+":live")=>({type:"binding",origin,role,status,display,lineage});
function validate(records){
 let accepted=[], rejected=[], duplicate=[];
 const seen=new Map(), conflict=new Set();
 for(const row of records){
  const anticipated=row.type==="history"?row.origin+":"+row.role:row.origin+":live";
  if(!["B","C"].includes(row.origin)||row.lineage!==anticipated||
     ![0,1].includes(row.role)||![0,1,2].includes(row.status)||
     (row.type!=="history"&&row.type!=="binding")){
      rejected.push({...row,reason:"SOURCE_OR_LINEAGE_MISMATCH"});continue;
  }
  if(row.type==="binding"&&row.status!==2){rejected.push({...row,reason:"NO_AFFIRMATIVE_CONSENT"});continue}
  const key=row.lineage;
  if(seen.has(key)){const prev=seen.get(key);
   if(prev.role===row.role&&prev.status===row.status&&prev.type===row.type){duplicate.push(row);continue}
   conflict.add(key);rejected.push({...row,reason:"CONTRADICTORY_LINEAGE"});continue;
  }
  seen.set(key,row);accepted.push(row);
 }
 return {accepted:accepted.filter(r=>!conflict.has(r.lineage)),rejected,duplicate};
}
function compatible(rows,w){
 return rows.every(r=>r.type==="history"?w[r.origin][r.role]===r.status:w.current===r.role)
}
const B=[record("B",0,target.B[0]),record("B",1,target.B[1])],C=[record("C",0,target.C[0]),record("C",1,target.C[1])];
const mir=B.map(r=>({...r,display:"C"}));
const trustedBind=binding("B",0);
const badSource=binding("C",0,2,"C","B:live");
const noConsent=binding("B",0,1);
const histCases=[
 ["none",[]],
 ["B only",B],
 ["B + mirror displayed by C",[...B,...mir]],
 ["independent B + C",[...B,...C]],
 ["independent B + C + live no consent",[...B,...C,noConsent]],
 ["independent B + C + source mismatch",[...B,...C,badSource]],
 ["B + live consented binding",[...B,trustedBind]],
 ["B + mirror + live consented binding",[...B,...mir,trustedBind]],
 ["independent B + C + live consented binding",[...B,...C,trustedBind]],
 ["two valid but conflicting binding claims under strict trust",[...B,...C,trustedBind,binding("C",1)]]
];
function histResult([name,rows]){
 const v=validate(rows);
 const candidates=H.filter(w=>compatible(v.accepted,w));
 const roles=[...new Set(candidates.map(w=>w.current))].sort();
 const currentPublic=[...new Set(candidates.map(w=>JSON.stringify([w.B[w.current],w.C[w.current]])))].sort().map(JSON.parse);
 const privateBits=[...new Set(candidates.map(w=>w.private[w.current]))].sort();
 return {name,candidates:candidates.length,roles,currentPublic,privateBits,accepted:v.accepted.length,duplicate:v.duplicate.length,rejected:v.rejected.map(r=>r.reason)};
}
const history=histCases.map(histResult);
// Full history cases over all 648 worlds. Test whether role, current profile or private bit is identified.
let fullNoBindRole=0,fullNoBindPublic=0,fullNoBindPrivate=0,fullBindRole=0,fullBindPublic=0,fullBindPrivate=0;
for(const t of H){
 const matches=H.filter(w=>eq(w.B,t.B)&&eq(w.C,t.C));
 const bound=matches.filter(w=>w.current===t.current);
 for(const [set,boundFlag] of [[matches,false],[bound,true]]){
  const r=new Set(set.map(w=>w.current)).size;
  const p=new Set(set.map(w=>JSON.stringify([w.B[w.current],w.C[w.current]]))).size;
  const m=new Set(set.map(w=>w.private[w.current])).size;
  if(boundFlag){fullBindRole+=r===1;fullBindPublic+=p===1;fullBindPrivate+=m===1;}
  else{fullNoBindRole+=r===1;fullNoBindPublic+=p===1;fullNoBindPrivate+=m===1;}
 }
}
// Witness robustness: one distinct origin may report the wrong role; no known honest origin.
// The independent-source constraint is an explicit axiom, not established from display names.
// Previous *historical* records remain exact in this layer; only live binding claims are faulty.
function oneFault(rows){
 const v=validate(rows);
 const independent=v.accepted.filter(r=>r.type==="binding");
 const roles=[0,1].filter(role=>independent.reduce((n,r)=>n+(r.role!==role),0)<=1);
 return {roles,origins:independent.length,duplicate:v.duplicate.length,rejected:v.rejected.map(r=>r.reason)};
}
const faultCases=[
 ["no binding",[]],
 ["single B claim role 0",[trustedBind]],
 ["B claim duplicated by C",[trustedBind,{...trustedBind,display:"C"}]],
 ["B and independent C agree role 0",[trustedBind,binding("C",0)]],
 ["B and independent C disagree",[trustedBind,binding("C",1)]],
 ["B plus C source-mismatched claim",[trustedBind,badSource]],
 ["B plus C refused new binding",[trustedBind,binding("C",0,1)]],
 ["B contradictory same-lineage copies",[trustedBind,binding("B",1,2,"C")]]
].map(([name,rows])=>({name,...oneFault(rows)}));
let independentWorlds=0,independentUnique=0,independentWrong=0,mirrorWorlds=0,mirrorWrongNaive=0,mirrorWrongDedup=0;
for(let truth=0;truth<2;truth++){
 for(let b=0;b<2;b++)for(let c=0;c<2;c++){
  if((b!==truth)+(c!==truth)>1)continue;independentWorlds++;const rr=oneFault([binding("B",b),binding("C",c)]).roles;
  if(rr.length===1){independentUnique++;independentWrong+=rr[0]!==truth;}if(!rr.includes(truth))throw Error("lost true role");
 }
 for(let b=0;b<2;b++){
  mirrorWorlds++;const copies=[binding("B",b),binding("B",b,2,"C")];
  mirrorWrongNaive+=(b!==truth);const rr=oneFault(copies).roles;
  if(rr.length===1&&rr[0]!==truth)mirrorWrongDedup++;if(!rr.includes(truth))throw Error("mirror lost true role");
 }
}
const faultExhaustive={independentWorlds,independentUnique,independentWrong,mirrorWorlds,mirrorWrongNaive,mirrorWrongDedup};
const result={map:{worlds:W.length,ref,loopTriples:{consistent,invalid,total:consistent+invalid},cases:mappings},history:{worlds:H.length,statuses,target,cases:history,allWorldChecks:{fullNoBindRole,fullNoBindPublic,fullNoBindPrivate,fullBindRole,fullBindPublic,fullBindPrivate}},faultCases,faultExhaustive};
const must=(b,msg)=>{if(!b)throw Error(msg)};
must(W.length===36&&consistent===36&&invalid===180,"loop census");
must(eq(mappings.map(x=>x.labeled),[36,6,6,6,1,1,1,0]),"mapping cases");
must(eq(mappings.map(x=>x.gaugeClasses),[6,6,6,1,1,1,1,0]),"gauge cases");
must(H.length===648,"history census");
must(eq(history.map(x=>x.candidates),[648,72,72,8,8,8,36,36,4,0]),"history cases");
must(fullNoBindRole===0&&fullNoBindPublic===72&&fullNoBindPrivate===0,"no-binding all-world results");
must(fullBindRole===648&&fullBindPublic===648&&fullBindPrivate===0,"bound all-world results");
must(eq(faultCases.map(x=>x.roles.length),[2,2,2,1,2,2,2,2]),"fault cases");
must(independentWorlds===6&&independentUnique===2&&independentWrong===0&&mirrorWorlds===4&&mirrorWrongNaive===2&&mirrorWrongDedup===0,"fault exhaustive");
return result;
}
console.log(JSON.stringify(main(),null,2));
