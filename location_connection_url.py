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

from urllib.request import urlopen
import json
from traingle_functions import traingle as tra
import pandas as pd
from get_key_stations import KeyStation as ks

class accese_api():
        
    #self.connectionurl = "http://transport.opendata.ch/v1/connections?from="
    def name_fix_for_api(self, name):                   # Cleans the users input for the api request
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
    
    
    def check_if_in_db(name):                           # Checks if the users input exists
        locationurl = "http://transport.opendata.ch/v1/locations?query="
        name        = accese_api().name_fix_for_api(name)
        response    = urlopen(locationurl+name)
        data1       = json.loads(response.read())
        placemat    = data1['stations']
        if placemat == []:
            return False
        else:
            return True

    # 'destination' in function is a string (name) or (x,y) tuple coordinates
    def conection_check(home, destination):             # Checks if there is a connection between home location and desired destination
        connectionurl = "http://transport.opendata.ch/v1/connections?from="
        url_part_2    = "&to="
        home          = accese_api().name_fix_for_api(home)
        
        if type(destination) == type("string"):
            destination = accese_api().name_fix_for_api(destination)
          
            response    = urlopen(connectionurl+home+url_part_2+destination)
            data1       = json.loads(response.read())
                
            if data1['connections'] == []:
                io = open("blackbox.json","r")
                blackbox = json.load(io)
                if destination in blackbox.keys():
                    accese_api().conection_check(home, blackbox[destination])
                else:
                    return "no connection"
            else:
                return data1
            
        else:
            # If the connections does not exists with api request, it looks the destination up in the black box
            # Calls the triangle calculation, when there is no connection over the api request
                
            # The 'destination' is a tupel ( with x,y coordinates)
            # The home location is taken out from the csv-file "key_station_result.csv"
            response    = urlopen("http://transport.opendata.ch/v1/locations?query="+home)
            data1       = json.loads(response.read())
            placemat    = data1['stations']
            
            home_cord   = (360,360)
            
            for i in placemat:
                x_home  = i['coordinate']['x'] 
                y_home  = i['coordinate']['y']
                
                if x_home == 'null' or y_home == 'null':
                    continue
                else:
                    home_cord = (x_home, y_home)
                    break
            if home_cord == (360,360):
                return "Error home Location not in system"
            
            list_points_triangle = tra.calc_triangel_points(home_cord, destination)
            
            #take out at end
            name    = "key_station_result.csv"
            keycity = pd.read_csv(name, header=None, index_col=0)
            """
            try:
                name    = "key_station_result.csv"
                keycity = pd.read_csv(name, header=None, index_col=0)
            except:
               ks.key_cities()
               name    = "key_station_result.csv"
               keycity = pd.read_csv(name, header=None, index_col=0)
            """
               
            name_keycity = "hold"
            x_keycity    = 0.0
            y_keycity    = 0.0
            
            list_points_in_triangle = []
            
            for i in range(457):
                if keycity[4][i] == 'reachable':
                    name_keycity = keycity[1][i]
                    x_keycity    = float(keycity[2][i])
                    y_keycity    = float(keycity[2][i])
                    if tra.PointInTriangle((x_keycity, y_keycity), list_points_triangle[0], list_points_triangle[1], list_points_triangle[2]):
                        rest_trav_distance = tra.line_of_sight_calculation(destination, (x_keycity, y_keycity))
                        list_points_in_triangle.append((name_keycity ,x_keycity, y_keycity, rest_trav_distance))
                    else:
                        continue
            
            tuple_with_smalest_distance_left = ('a',1,2,34)
            small_holder = 9999999.99
            
            a = True
            while a:
                if list_points_in_triangle == []:
                    a = False
                    return "no conection with triangle found"
                else:
                    for tup in list_points_in_triangle:
                        
                        if small_holder > tup[3]:
                            small_holder                     = tup[3]
                            tuple_with_smalest_distance_left = tup
                            
                    test_conection = accese_api().conection_check(home, tuple_with_smalest_distance_left[0])
                    
                    if test_conection == "no connection":
                        
                        list_points_in_triangle.remove(tuple_with_smalest_distance_left)
                        tuple_with_smalest_distance_left = ('a',1,2,34)
                        small_holder  = 9999999.99
                        continue
                    
                    else:
                        a = False
                        return test_conection
                
# TEST                
"""
p1 = "zurich"
p2 = (50,50)
a=accese_api().conection_check(p1,p2)
print(a)
"""
