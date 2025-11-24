import numpy as np
import matplotlib.pyplot as plt
import scipy.optimize as opt
from fitting_functions import *

data = np.loadtxt("tips.csv", delimiter=",", dtype=str)

bill = data[1:, 0].astype(float)
tip = data[1:, 1].astype(float)
pct_tip = data[1:, 6].astype(float)

params, cov = opt.curve_fit(linear, bill, tip)
m, b = params

plt.figure()
plt.scatter(bill, tip)
plt.plot(bill, linear(bill, m, b))
plt.xlabel("Bill (dollars)")
plt.ylabel("Tip (dollars)")
plt.title("Bill vs. Tip")
plt.grid(True)
plt.show()

print_equation(m, b, y_units="dollars", x_units="dollars")
#The equation of the line is: y = 0.1822147334760305 dollar/dollar x + -0.2922674321861712 dollar

params2, cov2 = opt.curve_fit(linear, bill, pct_tip)
m2, b2 = params2

plt.figure()
plt.scatter(bill, pct_tip)
plt.plot(bill, linear(bill, m2, b2))
plt.xlabel("Bill (dollars)")
plt.ylabel("PctTip (%)")
plt.title("Bill vs. Percent Tip")
plt.grid(True)
plt.show()

print_equation(m2, b2, y_units="%", x_units="dollars")
#The equation of the line is: y = 0.04881243245058734 %/dollar x + 15.509648326734885 %
