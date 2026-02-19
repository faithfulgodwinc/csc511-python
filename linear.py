# python program to apply linear regression on risk analysis
# importing neccessary libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

pit.rc("figure", figsize=(10, 6))

# reading data
data = pd.read_csv("risk_analysis_data.csv")
print(data.shape)
data.head()

#collecting x and y
x = data["Risk_Factor"].values  
y = data["Loss"].values

# to find the value of m and c

#mean x and y
mean_x = np.mean(x)
mean_y = np.mean(y)

# total number of values
n = len(x)

# using the formula to calculate m and c
numerator = 0
denominator = 0
for i in range(n):
    numerator += (x[i] - mean_x) * (y[i] - mean_y)
    denominator += (x[i] - mean_x) ** 2
m = numerator / denominator
c = mean_y - m * mean_x

# print coefficients
print("Coefficients:")
print("m =", m)
print("c =", c)

# plotting the regression line
max_x = np.max(x) + 100
min_x = np.min(x) - 100

# calculating the line values x and y
x_line = np.linspace(min_x, max_x, 1000)
y_line = m * x_line + c

# plotting line
plt.plot(x_line, y_line, color="red", label="Regression Line")
# plotting scatter points
plt.scatter(x, y, color="blue", label="Data Points")
plt.xlabel("Head siZe in cm3")

plt.ylabel("Brain weight in grams")
plt.legend()
plt.show()

# implementing r-square goodness of fit
ss_t = 0
ss_r = 0
for i in range(n):
    y_pred = m * x[i] + c
    ss_t += (y[i] - mean_y) ** 2
    ss_r += (y[i] - y_pred) ** 2
r2 = 1 - (ss_r / ss_t)
print("R-squared:", r2)