import math
x = [1,2,3,4,5]
y = [2,4,6,8,10]
tau = 1
q = float(input("Enter x: "))
n = len(x)
w = [math.exp(-(v-q)**2/(2*tau**2)) for v in x]
xm = sum(w[i]*x[i] for i in range(n))/sum(w)
ym = sum(w[i]*y[i] for i in range(n))/sum(w)
b = sum(w[i]*(x[i]-xm)*(y[i]-ym) for i in range(n))
b /= sum(w[i]*(x[i]-xm)**2 for i in range(n))
print("Prediction:", ym + b*(q-xm))