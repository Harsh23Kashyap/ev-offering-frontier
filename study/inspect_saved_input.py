"""Inspect a pinned legacy simulation input with a narrow pickle type allowlist.

No arbitrary find_class import fallback. Does not calculate scenario outcomes.
"""
import collections, io, json, pickle, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from numpy._core.multiarray import _reconstruct
from pandas._libs.internals import _unpickle_block
from pandas.core.internals.managers import BlockManager
from pandas.core.indexes.base import _new_Index
ROOT=Path(__file__).resolve().parents[1]
ALLOWED={
 ('collections','OrderedDict'):collections.OrderedDict,
 ('pandas.core.frame','DataFrame'):pd.DataFrame,
 ('pandas.core.internals.managers','BlockManager'):BlockManager,
 ('pandas._libs.internals','_unpickle_block'):_unpickle_block,
 ('numpy.core.multiarray','_reconstruct'):_reconstruct,
 ('numpy','ndarray'):np.ndarray,('numpy','dtype'):np.dtype,
 ('builtins','slice'):slice,
 ('pandas.core.indexes.base','_new_Index'):_new_Index,
 ('pandas.core.indexes.base','Index'):pd.Index,
 ('pandas.core.indexes.numeric','Int64Index'):pd.Index,
 ('pandas.core.indexes.range','RangeIndex'):pd.RangeIndex,
}
class InputReader(pickle.Unpickler):
 def find_class(self,module,name):
  if (module,name) not in ALLOWED:raise pickle.UnpicklingError(f'Unapproved type: {module}.{name}')
  return ALLOWED[module,name]
def load():
 raw=(ROOT/'sources/ASC-refined.dat').read_bytes()
 assert hashlib.sha256(raw).hexdigest()=='0ec0e7f10d10a44313a5068e46edcb6d4ff55523b75f3d527d9d3dfdf4c972b0'
 return InputReader(io.BytesIO(raw)).load()
if __name__=='__main__':
 data=load();inventory=[]
 for market,arms in data.items():
  for arm,obj in arms.items():
   record={'market':market,'arm':arm,'keys':list(obj)}
   for key,value in obj.items():
    if isinstance(value,pd.DataFrame):
     record[key]={'shape':list(value.shape),'columns':list(value.columns),'dtypes':{str(k):str(v) for k,v in value.dtypes.items()}}
     if key=='marketData':record[key]['first_three_vehicle_labels']=value['Model'].head(3).tolist()
    else:record[key]={'type':str(type(value))}
   inventory.append(record)
 print(json.dumps(inventory,indent=2));(ROOT/'sources/saved-input-inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
