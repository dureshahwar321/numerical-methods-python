# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 02:18:58 2026

@author: STUDENT
"""
# Eulers
a=0
b=2
a0=0.5
n=78
import numpy as np
def y(t):
    return ((t+1)**2)-0.5*np.exp(t)

import matplotlib.pyplot as plt


def f(t,x):
    return x-t**2+1
def Euler(f,a,b,n,a0):
    h=(b-a)/n
    t=a
    w=a0
    
    t_list = [t]
    w_list = [w]
    
    for i in range(1,n+1):
     w=w+h*f(t, w)
     t=a+i*h
     
     t_list.append(t)
     w_list.append(w)
     
    return np.array(t_list), np.array(w_list)
Euler(f, a, b, n, a0)


# print(Euler(f, a, b, n, a0))

t, w = Euler(f, a, b, n, a0)
y= y(t)
error=abs(y- w)

plt.plot(t, w,label='Euler (w)')
plt.plot(t, y,label='Exict (y)')
# plt.plot(t, error)
plt.show()