import numpy as np
import matplotlib.pyplot as plt
def f(t,y):
    w=1+y/t
    return w 
a=1
b=2
n=4
alpha=2
def euler (f,a,b,n,aplha):
    h=(b-a)/n
    w0=alpha
    t0=a
    w=[w0]
    t=[a]
    for i in range (n):
        w0=w0+h*f(t0,w0)
        t0=a+(i+1)*h
        w.append(w0)
        t.append(t0)
    return(t,w)
t,w_euler=euler(f,a,b,n,alpha)
def exact_solution(t):
    exact = t*np.log(t)+2*t
    return exact
tt=np.array(t)
exact=exact_solution(tt)
plt.semilogy(t,abs(exact-w_euler))

plt.xlabel("t")
plt.ylabel("Absolute Error")
plt.title("Euler Method Error")
plt.grid()
plt.show()
