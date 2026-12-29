from prev import *
import numpy as np
z=np.load('tank0.npz');V=np.load('rest.npz')['V'];G=z['G'];c=np.load('cloth.npz');reset();mesh('b',V,z['F'][G=='body']);mesh('h',c['hp'],c['hf'],(.04,.16,.08));mesh('j',c['jp'],c['jf'],(.06,.1,.22))
shoot('p2.png',[((0,-5.4,1),(0,0,.95),62),((4.2,-3,1.1),(0,0,.95),62),((.3,-3,1.3),(0,0,1.3),80),((-1.6,2.6,1.2),(0,0,1.2),70)])
