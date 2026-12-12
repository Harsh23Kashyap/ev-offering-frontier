"""Fixed-model source replay and exhaustive availability enumeration."""
from pathlib import Path
import contextlib,io,json,hashlib,itertools,platform,time
import numpy as np
import pandas as pd
from source_functions import predictNewVehicles
ROOT=Path(__file__).resolve().parents[1]
SCENARIOS={'MY2020':(200,1.4828),'MY2030':(300,1.)}
def choose(table,market,names):
 orders={'sales':list(range(12)),'standalone':sorted(range(12),key=lambda j:(-table[1<<j],j)),'hash':sorted(range(12),key=lambda j:hashlib.sha256(('availability-order|'+market+'|'+names[j]).encode()).hexdigest())}
 mask=0;g=[]
 for _ in range(12):
  gains=[j for j in range(12) if not mask>>j&1];best=max(table[mask|1<<j] for j in gains);j=next(j for j in gains if best-table[mask|1<<j]<=1e-14);g.append(j);mask|=1<<j
 orders['greedy']=g;rows=[]
 for k in range(13):
  options=[m for m in range(4096) if m.bit_count()==k];lo=min(options,key=lambda m:(table[m],m));hi=min(options,key=lambda m:(-table[m],m));r={'budget':k,'minimum':float(table[lo]),'minimum_mask':lo,'maximum':float(table[hi]),'maximum_mask':hi,'policies':{}}
  for name,order in orders.items():
   mask=sum(1<<j for j in order[:k]);r['policies'][name]={'mask':mask,'share':float(table[mask])}
  rows.append(r)
 return orders,rows

def main():
 out=ROOT/'results';out.mkdir(exist_ok=True);target=out/'first-results.json';assert not target.exists(),'Never overwrite first outcomes'
 meta=json.loads((ROOT/'inputs/manifest.json').read_text());results=[];start=time.time()
 for info in meta['conditions']:
  f=ROOT/info['path'];assert hashlib.sha256(f.read_bytes()).hexdigest()==info['sha256'];a=np.load(f);x=a['features'];params=a['parameters'];eligible=a['eligible'];ids=np.flatnonzero(eligible);cols=info['features'];basebev=a['existing_bev'];groups=a['group'][ids];asc=a['asc'];market=info['market'];oc_cv,oc_hev=(.4724,.7397) if market=='car' else (.4467,.7444)
  for scenario,(ran,price) in SCENARIOS.items():
   new=x[ids].copy()
   for name,val in [('bev',1),('hev',0),('bevRange',ran-300),('nobevFC',0)]:new[:,cols.index(name)]=val
   new[:,cols.index('price')]*=price;new[:,cols.index('oc')]*=np.where(a['is_hev'][ids],oc_hev,oc_cv)
   b=[];w=[];baseline=[];full=[];source_error=0.;source_sum=np.zeros(len(x)+len(new))
   for begin in range(0,len(params),500):
    par=params[begin:begin+500];u=x@par.T+asc[:,None];v=new@par.T+asc[ids,None];shift=np.maximum(u.max(axis=0),v.max(axis=0));eb=np.exp(u-shift);en=np.exp(v-shift);d=eb.sum(axis=0);bs=eb[basebev].sum(axis=0)/d;ww=np.vstack([en[groups==g].sum(axis=0)/d for g in range(12)]);allw=en.sum(axis=0)/d
    b.extend(bs.tolist());w.append(ww);baseline.extend(bs.tolist());full.extend(((bs+allw)/(1+allw)).tolist())
    df=pd.DataFrame(x,columns=cols);df['ASC']=asc;df['predictedMeanShare']=a['saved_share'];df['type']=np.where(a['is_hev'],'HEV',np.where(basebev,'BEV',np.where(eligible,'CV','PHEV')));df['Model']=['row'+str(i) for i in range(len(x))]
    with contextlib.redirect_stdout(io.StringIO()):src=predictNewVehicles(df,pd.DataFrame(par,columns=cols),newRange=ran,pricePremium=price,ocPropCV=oc_cv,ocPropHEV=oc_hev)
    expected=np.vstack([eb,en])/(d+en.sum(axis=0));means=expected.mean(axis=1);observed=src['predictedMeanShare'].to_numpy();source_error=max(source_error,float(np.max(np.abs(observed-means))));assert source_error<2e-10
    source_sum+=observed*len(par)
   bb=np.array(b);ww=np.concatenate(w,axis=1);table=np.zeros(4096);current=np.zeros(len(bb));old=0
   for step in range(4096):
    mask=step^(step>>1)
    if step:
     bit=(mask^old).bit_length()-1;current+=ww[bit] if mask>>bit&1 else -ww[bit]
    table[mask]=np.mean((bb+current)/(1+current));old=mask
   assert np.isfinite(table).all();orders,rows=choose(table,market,[g['name'] for g in info['groups']]);record={'id':info['id']+'-'+scenario,'market':market,'model':info['model'],'scenario':scenario,'draws':len(params),'original_alternatives':len(x),'all_new_alternatives':len(new),'groups':info['groups'],'pool_original_sales_fraction':info['pool_original_sales_fraction'],'baseline':float(np.mean(baseline)),'full_market':float(np.mean(full)),'source_alternative_max_error':source_error,'table':table.tolist(),'orders':orders,'budgets':rows}
   results.append(record);np.savez_compressed(out/(record['id']+'-masses.npz'),base_bev=bb,weights=ww);print('Completed',record['id'],flush=True)
 payload={'source':meta,'conditions':results,'runtime':{'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'seconds':time.time()-start},'scope':'fixed source coefficient draws; all4096 subsets of12 sales-selected nameplates; no new respondents/forecast/causal inference'};target.write_text(json.dumps(payload,separators=(',',':'))+'\n');print('TERMINAL',len(results),flush=True)
if __name__=='__main__':main()
