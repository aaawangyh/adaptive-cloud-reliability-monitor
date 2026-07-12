import numpy as np
import pandas as pd

SERVICES=["api","auth","database","payment","search"]

def generate_data(T=200,seed=42):
    np.random.seed(seed)
    rows=[]
    for t in range(T):
        for s in SERVICES:
            cpu=50+10*np.sin(t/15)+np.random.randn()*3
            latency=30+cpu*0.5+np.random.randn()*2
            error=max(0,0.01+np.random.randn()*0.005)
            if 80<t<110 and s=="payment":
                latency+=70
                error+=0.1
            rows.append([t,s,cpu,latency,error])
    return pd.DataFrame(rows,columns=["time","service","cpu","latency","error"])