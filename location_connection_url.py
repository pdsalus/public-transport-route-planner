#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 30 17:55:05 2022

@author: piotr
"""
from urllib.request import urlopen
import json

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

    def check_if_multiple_options(self, name):
        name = accese_api().name_fix_for_api(name)
        if 



if __name__ == '__main__':
    ap = accese_api()
    print(ap.check_if_in_db("zürich hb"))
    print(ap.check_if_in_db("aaaaaaaaaaaaaaaaaa"))