import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from sklearn.metrics import r2_score, mean_squared_error

#1.  
#Variables de response: u
#Variables de predictores: (aquellos que no hay que estimar) sin(q), dq, dqq
trayectory_data = pd.read_csv('trajectory_train.csv')

#2.
#
torque = smf.ols("u ~ qdd + qd + sin_q - 1", data=trayectory_data).fit() # si tenemos b0, no ponemos -1
print(torque.summary())
#0.2239
rse = np.sqrt(torque.mse_resid)
print(f"RSE: {rse:.4f}") # con .3f como en clase daba .224

#3.
# Ploteamos como piden
resid = torque.resid

print(f"Mean: {resid.mean():.4f}") #Mean: -0.0020
# Una media cercana a 0 indica que el modelo no 
# presenta un error sistemático global de sobreestimación o subestimación
print(f"Standard deviation: {resid.std():.4f}") #Standard deviation: 0.2238
# Indica cuánto se dispersan los residuos alrededor de cero. 
# Al acercarse al RSE tiene sentido

plt.figure(figsize=(8,3))
plt.plot(trayectory_data["t"], resid, ".")
plt.xlabel("Time")
plt.ylabel("Residual")
plt.show()
# No hay patrón en los residuos, no hay patrón sinosoidal,
# por lo que parece bien al estar los residuos distribuidos
# uniformemente con media 0

#4.
test_data = pd.read_csv('trajectory_test.csv')
u_pred = torque.predict(test_data)
mse=mean_squared_error(test_data["u"], u_pred)
rmse=np.sqrt(mse)
print(rmse) # 0.2230
r2=r2_score(test_data["u"], u_pred)
print(r2) # 0.9936
# con sobreajuste, el r2 bajaría, por lo que esto quiere decir que están bien ajustados