"""Project source input to numeric model arrays; no choice calculation."""
from pathlib import Path
import json, hashlib
import numpy as np
from inspect_saved_input import load
ROOT=Path(__file__).resolve().parents[1]
def main():
 data=load();out=ROOT/'inputs';out.mkdir(exist_ok=True);records=[]
 for market,models in data.items():
  frame=models['mixed']['marketData'].reset_index(drop=True)
  eligible=frame['type'].isin(['CV','HEV']).to_numpy()
  sales=frame.loc[eligible].groupby('Nameplate')['Sales'].sum()
  pool=sorted(sales.index,key=lambda x:(-sales[x],str(x)))[:12]
  groups=[{'name':str(n),'sales':float(sales[n]),'trim_count':int(((frame['Nameplate']==n)&eligible).sum())} for n in pool]
  for model,obj in models.items():
   df=obj['marketData'].reset_index(drop=True).copy();df['nobevFC']=0
   cols=[x for x in df.columns if x in obj['params'].columns]
   arrays={'features':df[cols].to_numpy(float),'parameters':obj['params'][cols].to_numpy(float),'asc':df['ASC'].to_numpy(float),'existing_bev':(df['type']=='BEV').to_numpy(),'eligible':eligible,'is_hev':(df['type']=='HEV').to_numpy(),'group':np.array([pool.index(n) if e and n in pool else -1 for n,e in zip(df['Nameplate'],eligible)]),'saved_share':df['predictedMeanShare'].to_numpy(float)}
   file=out/f'{market}-{model}.npz';np.savez_compressed(file,**arrays)
   records.append({'id':f'{market}-{model}','market':market,'model':model,'features':cols,'draws':len(arrays['parameters']),'original_alternatives':len(df),'eligible_trims':int(eligible.sum()),'groups':groups,'pool_original_sales_fraction':float(sum(sales[n] for n in pool)/df['Sales'].sum()),'path':str(file.relative_to(ROOT)),'sha256':hashlib.sha256(file.read_bytes()).hexdigest()})
 manifest={'source_commit':'72b0e47620eac4ea8ada45c0bfa40cab7232cd45','source_file_sha256':'0ec0e7f10d10a44313a5068e46edcb6d4ff55523b75f3d527d9d3dfdf4c972b0','conditions':records}
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print([(r['id'],r['draws'],[x['name'] for x in r['groups']]) for r in records])
if __name__=='__main__':main()
