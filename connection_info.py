# -*- coding: utf-8 -*-
"""
Created on Mon May 30 22:17:55 2022

@author: Prenuja Schlatter
"""
import urllib.request as ur
import urllib.parse as up
from urllib.request import urlopen
import json
import time
import ssl
import pandas as pd

ssl._create_default_https_context = ssl._create_unverified_context

response = urlopen("https://transport.opendata.ch/v1/connections?from=zurich&to=paris")
data1 = json.loads(response.read())

home = data1['from']['name']
destination = data1['to']['name']


class ConnectionInfo:
    def __init__(self, station):
        urlbase = "http://transport.opendata.ch/v1/stationboard"
        self.url = urlbase + "?station=" + up.quote(station)
    
    def show_travel(self,home,destination):
        
        x_home_coordinate = data1['from']['coordinate']['x']
        y_home_coordinate = data1['from']['coordinate']['y']
        

        x_destination_coordinate = data1['to']['coordinate']['x']
        y_destination_coordinate = data1['to']['coordinate']['y']
        
        print("Home: " + home)
        print(x_home_coordinate, y_home_coordinate)
        
        print("Destination: "+ destination)
        print(x_destination_coordinate, y_destination_coordinate)
        
        print("")
        for i in range(len(data1['connections'])):
            travel_time = data1['connections'][i]['duration']
            departure = data1['connections'][i]['from']['departureTimestamp']
            arrival = data1['connections'][i]['to']['arrivalTimestamp']
            print("Travel time for connection " + str(i+1) + ": " + str(travel_time))
            print("Departure: "+ str(time.ctime(departure)) + " / Arrival: "+ str(time.ctime(arrival)))
            print("***************************************************\n")
            
    def show_connection(self, number):
        s = ur.urlopen(self.url).read().decode("utf-8")

        stations = json.loads(s)

        print("Your next connections:")
        for entry in stations["stationboard"][:number]:
            print(entry["category"], entry["number"], "to", entry["to"], "in", round(entry["stop"]["departureTimestamp"] - time.time()), "seconds")

    def follow_up(self,destination, country):
        
        name    = "KeyCity_without space_.csv"
        keycity = pd.read_csv(name, header=None, index_col=0)
        keycity = keycity.fillna(' ')
        keycity_list = keycity.values.tolist()

        ES_list = keycity_list[0][0:12]
        DE_list = keycity_list[1][0:100]
        GB_list = keycity_list[2]
        IT_list = keycity_list[3][0:40]
        BE_list = keycity_list[4][0:71]
        LU_list = keycity_list[5][0:12]
        AT_list = keycity_list[6][0:107]
        NE_list = keycity_list[7][0:10]
        
        print("Your destination is beyond the reachable cities and stations.")
        if country == 'ES' and destination not in ES_list:
            print("Local trains/route in Spain can be looked up at https://www.renfe.com/es/en")
        elif country == 'DE' and destination not in DE_list:
            print("Local trains/route in Germany can be looked up at https://www.deutschebahn.com/en/")
        elif country == 'GB' and destination not in GB_list:
            print("Local trains/route in Great Britain can be looked up at https://www.nationalrail.co.uk/")
        elif country == 'IT' and destination not in IT_list:
            print("Local trains/route in Italy can be looked up at https://www.trenitalia.com/en.html")
        elif country == 'BE' and destination not in BE_list:
            print("Local trains/route in Belgium can be looked up at https://www.belgiantrain.be/en")
        elif country == 'LU' and destination not in LU_list:
            print("Local trains/route in Luxembourg can be looked up at https://www.cfl.lu/en-gb")
        elif country == 'AT' and destination not in AT_list:
            print("Local trains/route in Austria can be looked up at https://www.oebb.at/en/")
        elif country == 'NE' and destination not in NE_list:
            print("Local trains/route in Netherlands can be looked up at https://www.ns.nl/en/")
    


c = ConnectionInfo(destination)
c.show_travel(home, destination)
c.show_connection(5)
c.follow_up('Leptir', 'ES')

