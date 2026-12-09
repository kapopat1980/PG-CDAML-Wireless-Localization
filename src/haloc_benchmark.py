import argparse, json, os, time
import numpy as np
import pandas as pd
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.multioutput import MultiOutputRegressor
from sklearn.metrics import mean_squared_error
from sklearn.pipeline import make_pipeline

IDX = list(range(6,32)) + list(range(33,59))

def parse_csi(s):
    a=np.fromstring(str(s).strip()[1:-1], sep=',', dtype=np.float32)
    need=max(IDX)*2+1
    if a.size < need: return None
    z=[]
    for i in IDX:
        # mirrors public HALOC loader indexing convention
        z.append(complex(a[i*2], a[i*2-1]))
    return np.abs(np.asarray(z,np.complex64)).astype(np.float32)

def load_seq(path, stride=10):
    d=pd.read_csv(path)
    feats=[]; y=[]
    for j in range(0,len(d),stride):
        f=parse_csi(d.iloc[j]['data'])
        if f is not None:
            feats.append(f); y.append([d.iloc[j]['x'],d.iloc[j]['y'],d.iloc[j]['z']])
    return np.asarray(feats),np.asarray(y,dtype=np.float32)

def metrics(y,p):
    e=np.linalg.norm(p-y,axis=1)
    return {
      'n':int(len(e)), 'mean_error_m':float(e.mean()), 'sd_error_m':float(e.std(ddof=1)),
      'median_error_m':float(np.median(e)), 'rmse_position_m':float(np.sqrt(np.mean(e**2))),
      'p90_m':float(np.quantile(e,.90)), 'p95_m':float(np.quantile(e,.95)),
      'ci95_mean_m':[float(e.mean()-1.96*e.std(ddof=1)/np.sqrt(len(e))),float(e.mean()+1.96*e.std(ddof=1)/np.sqrt(len(e)))]
    }

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--data',required=True); ap.add_argument('--out',required=True); ap.add_argument('--stride',type=int,default=10)
    a=ap.parse_args()
    trX=[];trY=[]
    for i in [0,1,2,3]:
        X,Y=load_seq(os.path.join(a.data,f'{i}.csv'),a.stride); trX.append(X);trY.append(Y)
    Xtr=np.vstack(trX); ytr=np.vstack(trY)
    Xv,yv=load_seq(os.path.join(a.data,'4.csv'),a.stride)
    Xt,yt=load_seq(os.path.join(a.data,'5.csv'),a.stride)
    out={'dataset':'HALOC','split':{'train':['0','1','2','3'],'val':['4'],'test':['5']},'stride':a.stride,'provenance':'executed'}
    for k in [3,5,9]:
        model=make_pipeline(StandardScaler(),KNeighborsRegressor(n_neighbors=k,weights='distance'))
        t=time.perf_counter(); model.fit(Xtr,ytr); train_s=time.perf_counter()-t
        t=time.perf_counter(); pred=model.predict(Xt); infer_s=time.perf_counter()-t
        m=metrics(yt,pred); m.update({'train_s':train_s,'inference_s_total':infer_s,'inference_ms_per_sample':infer_s/len(Xt)*1000})
        out[f'KNN{k}']=m
    # lightweight ridge baseline is useful as a sanity control
    from sklearn.linear_model import Ridge
    ridge=make_pipeline(StandardScaler(),MultiOutputRegressor(Ridge(alpha=1.0)))
    t=time.perf_counter(); ridge.fit(Xtr,ytr); train_s=time.perf_counter()-t
    t=time.perf_counter(); pred=ridge.predict(Xt); infer_s=time.perf_counter()-t
    m=metrics(yt,pred); m.update({'train_s':train_s,'inference_s_total':infer_s,'inference_ms_per_sample':infer_s/len(Xt)*1000})
    out['Ridge']=m
    with open(a.out,'w') as f: json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))
if __name__=='__main__': main()
