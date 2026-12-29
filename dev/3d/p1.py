from prev import *
import numpy as np
z=np.load('tank0.npz');V=np.load('rest.npz')['V'];G=z['G'];reset();mesh('b',V,z['F'][G=='body'])
shoot('p1.png',[((0,-5.4,1),(0,0,.95),62),((4.2,-3,1.1),(0,0,.95),62),((1.6,-1.2,.95),(.42,0,.9),75),((-1.9,.6,.95),(-.42,0,.9),75)])
