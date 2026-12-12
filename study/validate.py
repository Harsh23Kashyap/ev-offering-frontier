"""Independent direct log-domain oracle. Never imports runner or source functions."""
from pathlib import Path
import json,hashlib,math
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
def main():
 data=json.loads((ROOT/'results/first-results.json').read_text());assert len(data['conditions'])==8;checks=edges=0;largest=0.;policychecks=0
 for r in data['conditions']:
  info=next(x for x in data['source']['conditions'] if x['id']==r['market']+'-'+r['model']);f=ROOT/info['path'];assert hashlib.sha256(f.read_bytes()).hexdigest()==info['sha256'];a=np.load(f);cols=info['features'];ids=np.flatnonzero(a['eligible']);p=a['parameters'];x=a['features'];base=[];weights=[];full=[];cv,hv=(.4724,.7397) if r['market']=='car' else (.4467,.7444);ran,price=(200,1.4828) if r['scenario']=='MY2020' else (300,1.)
  for start in range(0,len(p),251):
   q=p[start:start+251];u=np.broadcast_to(a['asc'][:,None],(len(x),len(q))).copy()
   for j in range(len(cols)):u+=np.outer(x[:,j],q[:,j])
   v=u[ids].copy()
   for name,newvalue in [('bev',1),('hev',0),('bevRange',ran-300),('nobevFC',0)]:
    j=cols.index(name);v+=np.outer(newvalue-x[ids,j],q[:,j])
   j=cols.index('price');v+=np.outer(x[ids,j]*(price-1),q[:,j]);j=cols.index('oc');v+=np.outer(x[ids,j]*(np.where(a['is_hev'][ids],hv,cv)-1),q[:,j])
   logd=np.logaddexp.reduce(u,axis=0);logb=np.logaddexp.reduce(u[a['existing_bev']],axis=0);b=np.exp(logb-logd);w=np.vstack([np.exp(np.logaddexp.reduce(v[a['group'][ids]==j],axis=0)-logd) for j in range(12)]);allw=np.exp(np.logaddexp.reduce(v,axis=0)-logd);base.extend(b.tolist());weights.append(w);full.extend(((b+allw)/(1+allw)).tolist())
  b=np.array(base);w=np.concatenate(weights,axis=1);saved=np.load(ROOT/'results'/(r['id']+'-masses.npz'));assert np.allclose(saved['base_bev'],b,atol=2e-10,rtol=0);assert np.allclose(saved['weights'],w,atol=2e-10,rtol=0);assert abs(np.mean(b)-r['baseline'])<2e-10;assert abs(np.mean(full)-r['full_market'])<2e-10
  table=np.array(r['table']);assert len(table)==4096
  for mask in range(4096):
   selected=[j for j in range(12) if mask>>j&1];mass=w[selected].sum(axis=0) if selected else np.zeros(len(b));value=float(np.mean((b+mass)/(1+mass)));error=abs(value-table[mask]);largest=max(largest,error);assert error<2e-10;checks+=1
   for j in range(12):
    if not mask>>j&1:assert table[mask|1<<j]>=table[mask]-2e-10;edges+=1
  names=[g['name'] for g in r['groups']];orders={'sales':list(range(12)),'standalone':sorted(range(12),key=lambda j:(-table[1<<j],j)),'hash':sorted(range(12),key=lambda j:hashlib.sha256(('availability-order|'+r['market']+'|'+names[j]).encode()).hexdigest())};greedy=[];mask=0
  for k in range(12):
   choices=[j for j in range(12) if not mask>>j&1];best=max(table[mask|1<<j] for j in choices);picked=min(j for j in choices if best-table[mask|1<<j]<=1e-14);greedy.append(picked);mask|=1<<picked
  orders['greedy']=greedy;assert orders==r['orders']
  for row in r['budgets']:
   k=row['budget'];values=[(table[m],m) for m in range(4096) if m.bit_count()==k];assert min(values)[1]==row['minimum_mask'];assert min(values,key=lambda t:(-t[0],t[1]))[1]==row['maximum_mask'];assert math.isclose(row['minimum'],min(v[0] for v in values),abs_tol=1e-12);assert math.isclose(row['maximum'],max(v[0] for v in values),abs_tol=1e-12)
   for name,order in orders.items():
    m=sum(2**j for j in order[:k]);assert row['policies'][name]['mask']==m;assert abs(row['policies'][name]['share']-table[m])<1e-12;policychecks+=1
  print('Validated',r['id'],flush=True)
 proof={'complete':True,'conditions':8,'independent_subset_values':checks,'monotone_edges':edges,'policy_values':policychecks,'max_subset_error':largest,'source_sha256':hashlib.sha256((ROOT/'results/first-results.json').read_bytes()).hexdigest(),'scope':'independent log-domain numerical reconstruction of fixed source model; no statistical generalization or forecast'};(ROOT/'results/independent-validation.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof))
if __name__=='__main__':main()
