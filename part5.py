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

#url = "http://transport.opendata.ch/v1/locations?query=A"
url = "http://transport.opendata.ch/v1/connections?from=8502113&to=8500073"

response = urlopen(url)

data = json.loads(response.read())
  
# print the json response
print(data)
print()
#print("Typ:", type(data))
print()
#print(data.keys())
#print(data['stations'])

a=data['stations']

#for i in a:
#    print(i['id'])