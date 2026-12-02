# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 20:30:46 2026

@author: talal
"""

from matplotlib import pyplot as plt
import numpy as np

v0 = 4
m = 70
p = 400
dt = 0.1
time = np.arange(0,200+dt,dt)

def myODE(P, m, v):
    return P/(m*v)
def euler(P, m, v, dt):
    return v + myODE(P,m,v)*dt

solution  = [v0]

for i in range(1, len(time)):
    solution.append(euler(p, m, solution[-1], dt))
    
plt.plot(time, solution, label = "y")
plt.legend()
plt.xlabel("Time")
plt.ylabel("Velocity")
plt.title("Velocity vs Time Bicycle")
plt.show()