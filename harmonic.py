# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 09:57:58 2026

@author: talal
"""

from matplotlib import pyplot as plt
import numpy as np

def myODEY(V, y):
    return V
def myODEV(V, y):
    return (-C*V) - ((k/m) * y)
def eulery(y, V,h):
    return y + myODEY(V, y)*h
def eulerV(y, V, h):
    return V + myODEV(V, y)*h

h = 0.01
m = 2
k = 3
V0 = 0
y0 = 2
timemin = 0
timemax = 20
t = np.arange(timemin, timemax, h)
solutiony = [y0]
solutionV = [V0]

#Uncomment which one you want
#C = 0
#C = np.sqrt((4*k)/m) #critically damped
#C = np.sqrt((4*k)/m) + 2 #overdamped
C = np.sqrt((4*k)/m) - 2 #underrdamped


#solver
for i in range(len(t) - 1):
    solutiony.append(eulery(solutiony[-1], solutionV[-1], h))
    solutionV.append(eulerV(solutiony[-1], solutionV[-1], h))
    
plt.plot(t, solutiony, label = "y")
plt.plot(t, solutionV, label = "V")
plt.legend()
plt.xlabel('time')
plt.ylabel('Position (m) or Velocity (m/s)')
plt.title("Underdamped") #I just hardcoded the titles :( 
plt.show()