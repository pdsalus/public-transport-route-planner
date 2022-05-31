#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__     = "Salustowicz Piotr, Schlatter Prenuja, Tomic Kristina"
__copyright__  = "Copyright 2022, the famous connection console"
__credits__    = {"Piotr Salustowicz": ["Implementation"], "Prenuja Schlatter": ["Implementation"], "Tomic Kristina": ["Implementation"]}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Salustowicz Piotr"
__email__      = "saluspio@students.zhaw.ch"
__status__     = "Waiting for review"

import numpy as np

class traingle():
    def calc_triangel_points (p1, p2):    # Defines and returns all the corner points in the traingle
                                          # p1 is a point of the triangle
        tri_point1 = p1
        tri_point2 = (0,0)
        tri_point3 = (0,0)
        
        for i in range(2):
            x1, y1 = p1[0], p1[1]
            x2, y2 = p2[0], p2[1]          # Initial data
            alp1   = np.pi / 9
            alp2   = np.pi / 2             # Initial data
            if i   == 1:
                alp1 = -alp1
                
            u      = x2 - x1
            v      = y2 - y1
            a3     = np.sqrt(u**2 + v**2)
            alp3   = np.pi - alp1 - alp2
            a2     = a3 * np.sin(alp2) / np.sin(alp3)
            RHS1   = x1 * u + y1 * v + a2 * a3 * np.cos(alp1)
            RHS2   = y2 * u - x2 * v - a2 * a3 * np.sin(alp1)
        
            x3     = (1 / (a3**2)) * ((u * RHS1) - (v * RHS2))
            y3     = (1 / (a3**2)) * ((v * RHS1) + (u * RHS2))
            x3     = np.round(x3, 10)
            y3     = np.round(y3, 10)
            if i == 1:
                tri_point3 = (x3, y3)
            else:
                tri_point2 = (x3, y3)
            
        return tri_point1, tri_point2, tri_point3
    
    
    def sign(self, p1, p2, p3):            # Subfunction for PointInTraingle
        return ((p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1]))

    def PointInTriangle(pt, v1, v2, v3):   # Function to figure out the points in traingle
        d1, d2, d3       = 0.0, 0.0, 0.0
        has_neg, has_pos = False, False

        d1               = traingle().sign(pt, v1, v2)
        d2               = traingle().sign(pt, v2, v3)
        d3               = traingle().sign(pt, v3, v1)

        has_neg = ((d1 < 0) or (d2 < 0) or (d3 < 0))
        has_pos = ((d1 > 0) or (d2 > 0) or (d3 > 0))

        return not(has_neg and has_pos)
    
    def line_of_sight_calculation (p1, p2): # Calculation of the distance between two points
        return np.round(np.sqrt((p2[0]-p1[0])**2+(p2[1]-p1[1])**2), 10)
