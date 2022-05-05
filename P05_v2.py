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


url = "http://transport.opendata.ch/v1/locations?query="
#urllib.urlopen(url.encode("UTF-8"))

#home location = Zurich HB / ID = 8503000
#url = "http://transport.opendata.ch/v1/connections?from=8503000&to="


name = "KeyCity_without space_.csv"
 
keycity = pd.read_csv(name, header=None, index_col=0)
keycity = keycity.fillna(' ')

df = pd.DataFrame(columns=['name','latitude','longitude'])


for row in range(0,9):
    for col in range(1,203):
        if keycity[col][row] != ' ':

            response = urlopen(url+keycity[col][row])

            data = json.loads(response.read())
  
            a=data['stations']

            for i in a:
                df = df.append({'name': i['name']}, 
                               {'latitude': i['coordinate']['x']}, 
                               {'longitude': i['coordinate']['y']})
               

                
            #for i in a:            
                #print(i['name'])
                #print(i['coordinate']['x'])
                #print(i['coordinate']['y'])


