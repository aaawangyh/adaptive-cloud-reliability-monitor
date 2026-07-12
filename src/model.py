import numpy as np

class AdaptiveRiskModel:
    def score(self,X):
        z=np.abs(X-X.mean(axis=0))
        return z.mean(axis=1)/(z.mean(axis=1).max()+1e-8)