import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
def evaluate(y_true,y_pred):
    y=np.asarray(y_true); p=np.asarray(y_pred); denom=np.abs(y).sum()
    return {'MAE':float(mean_absolute_error(y,p)),'RMSE':float(np.sqrt(mean_squared_error(y,p))),'R2':float(r2_score(y,p)) if len(y)>1 else None,'WAPE':float(np.abs(y-p).sum()/denom*100) if denom else None}
