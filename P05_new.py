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
#url = "http://transport.opendata.ch/v1/connections?from=8502113&to=8500073"

#=============================================================================
name = "KeyCity_without space_.csv"
 
keycity = pd.read_csv(name, header=None, index_col=0)

for row in range(1,9):
    for col in range(1,203):
        if keycity[col][row].notnan():
            response = urlopen(url+keycity[col][row])

            data = json.loads(response.read())
  
            a=data['stations']

            for i in a:
                print(i['name'])
                print(i['coordinate']['x'])
                print(i['coordinate']['y'])
    
 
#for indx in range(203):
#    for indy in range(8):
#       print(keycity[indx][indy])
#       print()

    
# =============================================================================
        

#print(keycity[1][0])
print(keycity)


response = urlopen(url)

data = json.loads(response.read())
  
a=data['stations']

for i in a:
    print(i['name'])
    print(i['coordinate']['x'])
    print(i['coordinate']['y'])
