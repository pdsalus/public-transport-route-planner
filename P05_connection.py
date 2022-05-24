#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 25 16:53:24 2022

@author: piotr
"""

import pandas as pd
import json
import urllib
from urllib.request import urlopen
import csv



# Prepration for the URL request
# Home location = Zurich HB / ID = 8503000
# =============================================================================
url1    = "http://transport.opendata.ch/v1/locations?query="

url2    = "http://transport.opendata.ch/v1/connections?from=8503000&to="
# =============================================================================



# Read precreated csv-file with key cities around the borders of CH and FR
# =============================================================================
name    = "KeyCity_without space_.csv"
 
keycity = pd.read_csv(name, header=None, index_col=0)
keycity = keycity.fillna(' ')
# =============================================================================



# If the key cities have a station, generate a df with the name and geolocation
# =============================================================================
key_station            = pd.DataFrame(columns=['name','latitude','longitude'])

for row in range(0,8):
    for col in range(1,202):
        if keycity[col][row] != ' ':

            response   = urlopen(url1+keycity[col][row])

            data1      = json.loads(response.read())
  
            placemat   = data1['stations']

            for i in placemat:
                key_station  = key_station.append(pd.DataFrame([[i['name'], 
                                                                 i['coordinate']['x'], 
                                                                 i['coordinate']['y']]], 
                                                                 columns=['name','latitude','longitude']
                                                                 )
                                                  )
             
key_station            = key_station.dropna()
# =============================================================================



# Prepare df key_station for url request
# =============================================================================
key_station['connection'] = ""
key_station['name']       = key_station['name'].str.replace(' ', '%20')
key_station['name']       = key_station['name'].str.replace('é', 'e')
key_station['name']       = key_station['name'].str.replace('ê', 'e')
key_station['name']       = key_station['name'].str.replace('è', 'e')
key_station['name']       = key_station['name'].str.replace('ü', 'u')
key_station['name']       = key_station['name'].str.replace('ö', 'o')
key_station['name']       = key_station['name'].str.replace('ô', 'o')
key_station['name']       = key_station['name'].str.replace('ä', 'a')
key_station['name']       = key_station['name'].str.replace('â', 'a')
key_station['name']       = key_station['name'].str.replace('Ö', 'O')
key_station['name']       = key_station['name'].str.replace('Ü', 'U')
key_station['name']       = key_station['name'].str.replace('É', 'E')
key_station['name']       = key_station['name'].str.replace('È', 'E')
key_station['name']       = key_station['name'].str.replace('Ê', 'E')
# =============================================================================



# Check if a connection exists between our home location and the key stations
# Home location = Zurich HB / ID = 8503000
# =============================================================================
for city in key_station['name']:   
    station               = str(city)
    request               = urlopen(url2+station)
    data2                 = json.loads(request.read())
    station_holder        = data2['stations']
    

    List = []
    if len(station_holder['from']) > 0 and len(station_holder['to']) > 0 :
        if station_holder['from'][0]['id'] and station_holder['to'][0]['id']:
            List.append('reachable')
        else:
             List.append('unreachable')

key_station['connection'] = List
# =============================================================================



# Count reachable stations from home location
# =============================================================================
#print(key_station.query('connection == "reachable"').connection.count())
#print((key_station.connection == 'reachable').sum())
# =============================================================================



# Save df 'key_station' as json-file
# =============================================================================
#key_station.to_json('key_stations.json')
# =============================================================================


