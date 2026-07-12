import sys,os
sys.path.append(os.path.join(os.path.dirname(__file__),'..'))

from src.data_generator import generate_data
from src.preprocessing import transform
from src.baseline import Baseline
from src.model import AdaptiveRiskModel

df=generate_data()
X=transform(df).values

print("Baseline anomalies:",Baseline().predict(X).sum())
print("Improved risk:",AdaptiveRiskModel().score(X).mean())