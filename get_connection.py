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
url2    = "http://transport.opendata.ch/v1/connections?from=8503000&to="
# =============================================================================


# Open key station csv-file
# =============================================================================
name    = "key_stations.csv"
 
key_station = pd.read_csv(name, header=0)
# =============================================================================



# Check if a connection exists between our home location and the key stations
# Home location = Zurich HB / ID = 8503000
# =============================================================================
List = []

for city in key_station['name']:   
    station               = str(city)
    request               = urlopen(url2+station)
    data2                 = json.loads(request.read())
    station_holder        = data2['stations']
    

    if len(station_holder['from']) > 0 and len(station_holder['to']) > 0 :
        if station_holder['from'][0]['id'] and station_holder['to'][0]['id']:
            List.append('reachable')
        else:
            List.append('unreachable')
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
key_station.to_csv('key_station_result.csv')
# =============================================================================



