import pandas as pd

# -- 1)

train_data = pd.read_csv('runs_train_ready.csv')
test_data = pd.read_csv('runs_test_ready.csv')

print(train_data.shape)
# (1440000, 30)

# Run 89 of the training set
run = train_data[train_data["run"] == 89]
columns = ["t", "r1", "r2", "tau_ext1", "tau_ext2", "link", "y"]
# Extraemos un conjunto de columna
rise = run[(run["t"] >= 2.27) & (run["t"] < 2.40)]
print(rise[columns].iloc[::10])

"""             t        r1        r2  tau_ext1  tau_ext2  link    y
	1042270  2.27 -0.266022  0.146283  0.000000       0.0     0  0.0
	1042280  2.28 -0.180100  0.174537 -0.195948       0.0     1  1.0
	1042290  2.29 -0.713815  0.074103 -0.394244       0.0     1  1.0
	1042300  2.30 -0.749910  0.116992 -0.591989       0.0     1  1.0
	1042310  2.31 -0.401041  0.225447 -0.789283       0.0     1  1.0
	1042320  2.32 -1.210535  0.068284 -0.986227       0.0     1  1.0 # r1 empezó a aumentar mientras que r2 no se da cuenta
	1042330  2.33 -1.610681  0.013791 -1.182915       0.0     1  1.0
	1042340  2.34 -2.252189 -0.082891 -1.379451       0.0     1  1.0
	1042350  2.35 -1.390393  0.154899 -1.575917       0.0     1  1.0
	1042360  2.36 -1.647179  0.129279 -1.772398       0.0     1  1.0
	1042370  2.37 -1.903337  0.128384 -1.968957       0.0     1  1.0
	1042380  2.38 -3.022834 -0.116793 -2.165565       0.0     1  1.0
	1042390  2.39 -2.518605  0.025544 -2.362201       0.0     1  1.0 """

# Otros contactos
# print(run[run["t"] >= 6.551][columns].head(7))
# print(run[run["t"] >= 6.700][columns].head(3))


#residuals = model.resid
