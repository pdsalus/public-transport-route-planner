#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri May 27 16:13:36 2022

@author: piotr
"""

import numpy as np

"""
bame_of_loc = "test"

x_loc = 100.011
y_loc = 100.011

hom_loc = (x_loc, y_loc)

imput_ew_locatio = "imput"

#check if ormal reachable
    #if yeas output coectio
    
    
#if o the chak we rout 20%

imput_x_loc = 0.123
imput_y_loc = 0.123

end_loc = (imput_x_loc, imput_y_loc)
"""
#####
def sign (p1, p2, p3):
    return ((p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1]))

def PointInTriangle (pt, v1, v2, v3):

    d1, d2, d3 = 0.0, 0.0, 0.0
    has_neg, has_pos = False, False

    d1 = sign(pt, v1, v2)
    d2 = sign(pt, v2, v3)
    d3 = sign(pt, v3, v1)

    has_neg = ((d1 < 0) or (d2 < 0) or (d3 < 0))
    has_pos = ((d1 > 0) or (d2 > 0) or (d3 > 0))

    return not(has_neg and has_pos)
######

def calc_triangel_points (p1, p2):
    #p1 is a point of the triangle
    tri_point1 = p1
    tri_point2 = (0,0)
    tri_point3 = (0,0)
    for i in range(2):
        x1, y1= p1[0], p1[1]
        x2, y2= p2[0], p2[0] # initial data
        alp1 = np.pi / 9
        alp2 = np.pi / 2 # initial data
        if i == 1:
            alp1 = -alp1
        u = x2 - x1
        v = y2 - y1
        a3 = np.sqrt(u**2 + v**2)
        alp3 = np.pi - alp1 - alp2
        a2 = a3 * np.sin(alp2) / np.sin(alp3)
        RHS1 = x1 * u + y1 * v + a2 * a3 * np.cos(alp1)
        RHS2 = y2 * u - x2 * v - a2 * a3 * np.sin(alp1)
    
        x3 = (1 / (a3**2)) * ((u * RHS1) - (v * RHS2))
        y3 = (1 / (a3**2)) * ((v * RHS1) + (u * RHS2))
        x3 = np.round(x3, 8)
        y3 = np.round(y3, 8)
        if i == 1:
            tri_point3 = (x3, y3)
        else:
            tri_point2 = (x3, y3)
        
    return tri_point1, tri_point2, tri_point3
#####
"""
#test
pt1 = (0,1)
pt2 = (0,0)

print(calc_triangel_points(hom_loc, end_loc))
"""
#####

def line_of_sight_calculation (p1, p2):
    return np.round(np.sqrt((p2[0]-p1[0])**2+(p2[1]-p1[1])**2), 8)
#####
"""
pt1 = (1.12398,14.219847987)
pt2 = (0,0)
print(line_of_sight_calculation(pt1,pt2)
"""