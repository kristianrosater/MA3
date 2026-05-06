""" MA3.py

Student:
Mail:
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc
import functools

def approximate_pi(n): # Ex1
    #n is the number of points
    # Write your code here
    cord_list=[]
    colors=[]
    n_c=0
    for e in range(n):
        random_x=random.uniform(-1,1)
        random_y=random.uniform(-1,1)
        cord_list.append((random_x, random_y))
            
        if random_x**2+random_y**2<=1:
            n_c+=1
        pi_approx=4*n_c/n
    return pi_approx

def sphere_volume(n, d): #Ex2, approximation
    #n is the number of points
    # d is the number of dimensions of the sphere 
    all_points=[[random.uniform(-1,1) for i in range(d)] for i in range(n)]
    def avstånd_test(point):
        kvad_coord=map(lambda x:x**2,point)
        avstånd=functools.reduce(lambda x,y:x+y, kvad_coord)
        
        return avstånd <=1
    n_s=list(filter(avstånd_test,all_points))
    volume=len(n_s)/n*2**d
    return volume

def hypersphere_exact(n,d): #Ex2, real value
     #n is the number of points
    # d is the number of dimensions of the sphere 
    return (m.pi**(d/2))/(m.gamma(d/2+1))

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    with future.ProcessPoolExecutor() as ex:
        list_n=[n]*np
        list_d=[d]*np
        resultat=list(ex.map(sphere_volume,list_n,list_d))
        medel_res=sum(resultat)/len(resultat)
    return medel_res

#Ex4: parallel code - parallelize actual computations by splitting data
def sphere_volume_parallel2(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    delar=n//np
    with future.ProcessPoolExecutor() as ex:
        list_n=[delar]*np
        list_d=[d]*np
        resultat=list(ex.map(sphere_volume,list_n,list_d))
        medel_res=sum(resultat)/len(resultat)
    return medel_res
    
def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    #Ex3
    n = 100000
    d = 11
    resultat=[]
    start = pc()
    for y in range (10):
        a=sphere_volume(n,d)
        resultat.append(a)
    average_resultat=sum(resultat)/len(resultat)
    stop = pc()
    print(average_resultat)
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")
    start1=pc()
    sphere_volume_parallel1(n,d)
    stop1=pc()
    print(f"parallel time is {stop1-start1}")
    

    #Ex4
    n = 1000000
    d = 11
    start = pc()
    a=sphere_volume(n,d)
    stop = pc()
    print(a)
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")
    start2=pc()
    sphere_volume_parallel2(n,d)
    stop2=pc()
    print(f"parallel time is {stop2-start2}")
    
    

    
    

if __name__ == '__main__':
	main()
