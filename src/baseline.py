from sklearn.ensemble import IsolationForest

class Baseline:
    def predict(self,X):
        model=IsolationForest(random_state=0)
        return (model.fit_predict(X)==-1).astype(int)