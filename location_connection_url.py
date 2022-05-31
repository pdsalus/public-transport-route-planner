#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 30 17:55:05 2022

@author: piotr
"""
from urllib.request import urlopen
import json
from traingle_functions import traingle as tra
import pandas as pd

class accese_api():
        
    #self.connectionurl = "http://transport.opendata.ch/v1/connections?from="
    def name_fix_for_api(self, name):
        name       = name.replace(' ', '%20')
        name       = name.replace('é', 'e')
        name       = name.replace('ê', 'e')
        name       = name.replace('è', 'e')
        name       = name.replace('ü', 'u')
        name       = name.replace('ö', 'o')
        name       = name.replace('ô', 'o')
        name       = name.replace('ä', 'a')
        name       = name.replace('â', 'a')
        name       = name.replace('Ö', 'O')
        name       = name.replace('Ü', 'U')
        name       = name.replace('É', 'E')
        name       = name.replace('È', 'E')
        name       = name.replace('Ê', 'E')
        return name
    
    
    def check_if_in_db(self, name):
        locationurl = "http://transport.opendata.ch/v1/locations?query="
        name = accese_api().name_fix_for_api(name)
        response   = urlopen(locationurl+name)
        data1      = json.loads(response.read())
        placemat   = data1['stations']
        if placemat == []:
            return False
        else:
            return True

    #destination is a string (name) or (x,y) tuple coordinates
    def conection_check(self, home, destination):
        connectionurl = "http://transport.opendata.ch/v1/connections?from="
        url_part_2 = "&to="
        if type(destination) == type("string"):
            home = accese_api().name_fix_for_api(home)
            destination = accese_api().name_fix_for_api(destination)
            
            response   = urlopen(connectionurl+home+url_part_2+destination)
            data1      = json.loads(response.read())
            return data1
            
        else:
            #check if in black box data else
            
            #triangle bullshit
            #home und destination sind tupel (x,y)
            list_points_triangle = tra.calc_triangel_points(home, destination)
            #print(list_points_triangle)
            
            name    = "key_station_result.csv"
            keycity = pd.read_csv(name, header=None, index_col=0)
            print(len(keycity))
            print(keycity[1][456])
            print(keycity)
            
            test_pt = (1,1)
            list_points_in_triangle = []
            
            if tra.PointInTriangle(test_pt, list_points_triangle[0], list_points_triangle[1], list_points_triangle[2]):
                print()


p1 = (0,0)
p2 = (10,10)
a=accese_api().conection_check(p1,p2)

