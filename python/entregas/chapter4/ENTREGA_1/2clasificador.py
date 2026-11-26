import numpy as np
import pandas as pd
import statsmodels.api as sm

train_data = pd.read_csv('runs_train_ready.csv')
test_data = pd.read_csv('runs_test_ready.csv')

# Keep only the samples that can be used to fit the model:
# y = 1 or y = 0
# (y is blank, read as NaN, at the samples that are not used).
labelled = train_data[train_data["y"].notna()]

# Balanced sample: all the samples with y = 1 and as many samples
# with y = 0, chosen at random (random_state makes the choice
# reproducible)
positives = labelled[labelled["y"] == 1]
negatives = labelled[labelled["y"] == 0].sample(n=len(positives),
                                                random_state=0) # Desaparece la aleatoriedad

fit_data = pd.concat([positives, negatives])
""" print("samples used to fit the model:", len(fit_data),
     " with y = 1:", len(positives),
     " with y = 0:", len(negatives)) """

# Binary logistic regression fitted by maximum likelihood
predictors = ["abs_r1", "abs_r2", "mean20_r1", "mean20_r2",
              "abs_r1_hp", "abs_r2_hp", "abs_d50_r1", "abs_d50_r2",
              "r1_qd1", "r2_qd2"]

# Predictors and a column of ones.
X = sm.add_constant(fit_data[predictors])

y = fit_data["y"]
model = sm.Logit(y, X).fit()

# Coefficients, standar errors, z-statistics, p-values and
# 95 % intervals.
print(model.summary())

""" Optimization terminated successfully.
         Current function value: 0.374182
         Iterations 12
                           Logit Regression Results                           
==============================================================================
Dep. Variable:                      y   No. Observations:                22508
Model:                          Logit   Df Residuals:                    22497
Method:                           MLE   Df Model:                           10
Date:                Mon, 26 Oct 2026   Pseudo R-squ.:                  0.4602
Time:                        12:28:13   Log-Likelihood:                -8422.1
converged:                       True   LL-Null:                       -15601.
Covariance Type:            nonrobust   LLR p-value:                     0.000
==============================================================================
                 coef    std err          z      P>|z|      [0.025      0.975]
------------------------------------------------------------------------------
const         -2.6177      0.048    -55.090      0.000      -2.711      -2.525
abs_r1        -0.0394      0.080     -0.493      0.622      -0.196       0.117
abs_r2         0.6690      0.335      1.999      0.046       0.013       1.325
mean20_r1      0.8447      0.091      9.234      0.000       0.665       1.024
mean20_r2     -0.4060      0.345     -1.178      0.239      -1.081       0.269
abs_r1_hp      3.0730      0.102     30.096      0.000       2.873       3.273
abs_r2_hp      0.0659      0.360      0.183      0.855      -0.639       0.771
abs_d50_r1    -0.0501      0.093     -0.536      0.592      -0.233       0.133
abs_d50_r2     2.9526      0.369      7.999      0.000       2.229       3.676
r1_qd1         0.0092      0.056      0.166      0.868      -0.100       0.118
r2_qd2         0.1888      0.143      1.318      0.187      -0.092       0.470
==============================================================================

Possibly complete quasi-separation: A fraction 0.17 of observations can be
perfectly predicted. This might indicate that there is complete
quasi-separation. In this case some parameters will not be identified. """

# Change of the lof-odds per standard deviation of each predictor
beta_sigma = model.params[predictors] * fit_data[predictors].std() # Aquí estandarizamos los datos para comparar los coefs.
print("\nChange of the log-odds per standard deviation:")
print(beta_sigma.sort_values(key=abs, ascending=False).round(2))

"""Change of the log-odds per standard deviation:
abs_r1_hp     8.16 # Si son significativos, será los más importantes
abs_d50_r2    2.97
mean20_r1     2.90
abs_r2        1.25
r2_qd2        1.05
mean20_r2    -0.70
abs_r1       -0.15
abs_d50_r1   -0.10
abs_r2_hp     0.09
r1_qd1        0.02
dtype: float64 """

