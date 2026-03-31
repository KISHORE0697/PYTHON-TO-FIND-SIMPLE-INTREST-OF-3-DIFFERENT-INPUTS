si = lambda p, t, r : (p*t*r)/100

p1 = int(input ("Enter the value of p1 = "))
p2 = int(input ("Enter the value of p2 = "))
p3 = int(input ("Enter the value of p3 = "))

t1 = float(input ("Enter the duration of t1 = "))
t2 = float(input ("Enter the duration of t2 = "))
t3 = float(input ("Enter the duration of t3 = "))

r1 = float(input ("Enter the intrest rate of r1 = "))
r2 = float(input ("Enter the intrest rate of r2 = "))
r3 = float(input ("Enter the intrest rate of r3 = "))

si1 = si(p1,t1,r1)
si2 = si(p2,t2,r2)
si3 = si(p3,t3,r3)


print ("SI1: ", si1)
print ("SI2: ", si2)
print ("SI3: ", si3)
