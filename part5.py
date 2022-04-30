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


url = "http://transport.opendata.ch/v1/locations?query=Zurich"
#urllib.urlopen(url.encode("UTF-8"))
#url = "http://transport.opendata.ch/v1/connections?from=8502113&to=8500073"

# =============================================================================
# name = "KeyCities_.csv"
# 
# keycity = pd.read_csv(name, sep = ',', header=None)
# keycity = keycity.str.replace(' ', '')
# 
# for indx in range(203):
#     for indy in range(8):
#         print(keycity[indx][indy])
#         print()
#         
# =============================================================================
        

#print(keycity[1][0])
#print(keycity)
#url = url.encode('utf-8')

response = urlopen(url)

data = json.loads(response.read())
  
# print the json response
#print(data)
print()
#print("Typ:", type(data))
print()
#print(data.keys())
#print(data['stations'])


a=data['stations']

for i in a:
    print(i['name'])
    print(i['coordinate']['x'])
    print(i['coordinate']['y'])