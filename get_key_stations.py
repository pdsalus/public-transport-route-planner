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


import pandas as pd
import json
from urllib.request import urlopen


class KeyStation():
    def key_cities(): 
        # Prepration for the URL request
        # =============================================================================
        url1    = "http://transport.opendata.ch/v1/locations?query=" 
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

        # Save df 'key_station' as csv-file
        # =============================================================================
        key_station.to_csv('key_stations.csv', index = False)
        # =============================================================================
        
        KeyStation().key_station()
        return 0
    
    def key_station():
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
        
        # Save df 'key_station' as csv-file
        # =============================================================================
        key_station.to_csv('key_station_result.csv')
        # =============================================================================
        
        KeyStation().key_station_completed()
        return 0
    
    def key_station_completed():
        
        # Open again KeyCity_without space_.csv
        # =============================================================================
        name    = "KeyCity_without space_.csv"
        
        keycity = pd.read_csv(name, header=None, index_col=0)
        keycity = keycity.fillna(' ')
        # =============================================================================
        
        # Turn the df keycity into country lists
        # =============================================================================
        keycity_list = keycity.values.tolist()
        
        ES_list = keycity_list[0][0:12]
        DE_list = keycity_list[1][0:100]
        GB_list = keycity_list[2]
        IT_list = keycity_list[3][0:40]
        BE_list = keycity_list[4][0:71]
        LU_list = keycity_list[5][0:12]
        AT_list = keycity_list[6][0:107]
        NE_list = keycity_list[7][0:10]
        # =============================================================================
        
        # Open key_station_result.csv
        # =============================================================================
        name    = "key_station_result.csv"
        keystation = pd.read_csv(name, header=0, index_col=0)
        # =============================================================================
        
        # Add to df keystation the country where the stations are located
        # =============================================================================
        keystation['country'] = ""
        
        i = 0
        for city in keystation['name']:
            if city in ES_list:
                keystation['country'][i] = 'ES'
                i += 1
            elif city in DE_list:
                keystation['country'][i] = 'DE'
                i += 1
            elif city in GB_list:
                keystation['country'][i] = 'GB'
                i += 1
            elif city in IT_list:
                keystation['country'][i] = 'IT'
                i += 1
            elif city in BE_list:
                keystation['country'][i] = 'BE'
                i += 1
            elif city in LU_list:
                keystation['country'][i] = 'LU'
                i += 1
            elif city in AT_list:
                keystation['country'][i] = 'AT'
                i += 1
            elif city in NE_list:
                keystation['country'][i] = 'NE'
                i += 1
            else:
                keystation['country'][i] = 'NONE'  # For further use the 'NONE' countries were manually added
                i += 1
        # =============================================================================
                
        # Save df 'keystation' as csv-file
        # =============================================================================
        keystation.to_csv('keystations.csv', index = False) # For further use the 'NONE' countries were manually added
        # =============================================================================
        
        return 0
