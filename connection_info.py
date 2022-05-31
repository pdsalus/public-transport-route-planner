# -*- coding: utf-8 -*-

__author__     = "Salustowicz Piotr, Schlatter Prenuja, Tomic Kristina"
__copyright__  = "Copyright 2022, the famous connection console"
__credits__    = {"Piotr Salustowicz": ["Implementation"], "Prenuja Schlatter": ["Implementation"], "Tomic Kristina": ["Implementation"]}
__license__    = "NO"
__version__    = "1.2"
__maintainer__ = "Salustowicz Piotr"
__email__      = "saluspio@students.zhaw.ch"
__status__     = "Waiting for review"

import urllib.request as ur
import urllib.parse as up
from urllib.request import urlopen
import json
import time
import ssl
import pandas as pd
from traingle_functions import traingle as tra
import numpy as np

ssl._create_default_https_context = ssl._create_unverified_context

# FOR TEST
response = urlopen("https://transport.opendata.ch/v1/connections?from=zurich&to=paris")
data1    = json.loads(response.read())

home        = data1['from']['name']
destination = data1['to']['name']


class ConnectionInfo(): # Displays the possible connections from the home location to the destination
    def __init__(self, station):
        urlbase  = "http://transport.opendata.ch/v1/stationboard"
        self.url = urlbase + "?station=" + up.quote(station)
    
    
    #### habe cod dazugetan
    def show_travel(self,home,destination, data1, destination_loc): # For each connection station, it determines the nextpossible connection including travel, departure and arrival time
        
        x_home_coordinate        = data1['from']['coordinate']['x']
        y_home_coordinate        = data1['from']['coordinate']['y']
        

        x_destination_coordinate = data1['to']['coordinate']['x']
        y_destination_coordinate = data1['to']['coordinate']['y']
        
        print('\n')
        print("Home: " + home)
        print(x_home_coordinate, y_home_coordinate)
        
        print("Destination: "+ destination)
        print(x_destination_coordinate, y_destination_coordinate)
       
        procent = 0.0
        if destination_loc == (360,360):
            print("0% of the travel way is left")
        else:
            distanze_finnal_destination_home = tra.line_of_sight_calculation((float(x_home_coordinate), float(y_home_coordinate)), destination_loc)
            distanze_home_station = tra.line_of_sight_calculation((float(x_home_coordinate), float(y_home_coordinate)), (float(x_destination_coordinate), float(y_destination_coordinate)))
            procent = (distanze_home_station/distanze_finnal_destination_home) * 100 - 100
            print(procent, "% of the travel way is left")
  
        print("")
        for i in range(len(data1['connections'])):
            travel_time = data1['connections'][i]['duration']
            departure   = data1['connections'][i]['from']['departureTimestamp']
            arrival     = data1['connections'][i]['to']['arrivalTimestamp']
            print("Travel time for connection " + str(i+1) + ": " + str(travel_time))
            print("Departure: "+ str(time.ctime(departure)) + " / Arrival: "+ str(time.ctime(arrival)))
            print("***************************************************\n")
    
        return np.round(procent, 0)
            
    def show_connection(self, number): # For each station, it shows the remaining seconds until departure
        s        = ur.urlopen(self.url).read().decode("utf-8")

        stations = json.loads(s)

        print("Your next connections:")
        for entry in stations["stationboard"][:number]:
            print(entry["category"], entry["number"], "to", entry["to"], "in", round(entry["stop"]["departureTimestamp"] - time.time()), "seconds")

    def follow_up(self): # Database based on public transport se arch interfaces per country, which leads the user to the website with transport information of the counrty
        
        country    = input('Please enter the country of your Destination (ES, DE, GB, IT, BE, LU, AT or NE):')
        
        print("Your destination is beyond the reachable cities and stations.")
        if country   == 'ES':
            print("Local trains/route in Spain can be looked up at https://www.renfe.com/es/en")
        elif country == 'DE':
            print("Local trains/route in Germany can be looked up at https://www.deutschebahn.com/en/")
        elif country == 'GB':
            print("Local trains/route in Great Britain can be looked up at https://www.nationalrail.co.uk/")
        elif country == 'IT':
            print("Local trains/route in Italy can be looked up at https://www.trenitalia.com/en.html")
        elif country == 'BE':
            print("Local trains/route in Belgium can be looked up at https://www.belgiantrain.be/en")
        elif country == 'LU':
            print("Local trains/route in Luxembourg can be looked up at https://www.cfl.lu/en-gb")
        elif country == 'AT':
            print("Local trains/route in Austria can be looked up at https://www.oebb.at/en/")
        elif country == 'NE':
            print("Local trains/route in Netherlands can be looked up at https://www.ns.nl/en/")
        else:
            print('The country is not recognizable... \nPlease choose from the given list.')
            ConnectionInfo().follow_up()

# TEST
"""
c = ConnectionInfo(destination)
c.show_travel(home, destination)
c.show_connection(5)
c.follow_up()
"""
