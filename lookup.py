# -*- coding: utf-8 -*-

"""
Created on Fri May 06 10:08:36 2022

@author: Prenuja Schlatter

Build a database based on public transport se arch interfaces per country. For
example, in Spain, trains can be looked up at renfe.es . These will be used to
guide the user beyond the reachable cities and stations.

"""

keycity = ''

print("Your destination is beyond the reachable cities and stations.")
if keycity == 'ES' and keycity not in list:
    print("Local trains/route in Spain can be looked up at https://www.renfe.com/es/en")
elif keycity == 'DE' and keycity not in list:
    print("Local trains/route in Germany can be looked up at https://www.deutschebahn.com/en/")
elif keycity == 'GB' and keycity not in list:
    print("Local trains/route in Great Britain can be looked up at https://www.nationalrail.co.uk/")
elif keycity == 'IT' and keycity not in list:
    print("Local trains/route in Italy can be looked up at https://www.trenitalia.com/en.html")
elif keycity == 'BE' and keycity not in list:
    print("Local trains/route in Belgium can be looked up at https://www.belgiantrain.be/en")
elif keycity == 'LU' and keycity not in list:
    print("Local trains/route in Luxembourg can be looked up at https://www.cfl.lu/en-gb")
elif keycity == 'AT' and keycity not in list:
    print("Local trains/route in Austria can be looked up at https://www.oebb.at/en/")
elif keycity == 'NE' and keycity not in list:
    print("Local trains/route in Netherlands can be looked up at https://www.ns.nl/en/")



"""
Build a (textual) search interface. Ask the user’s home location in Switzerland
and desi red destination somewhere in the neighbouring countries Europe,
symbolised by the violet colour in the map below.
"""

home_location = input("Enter your home location in Switzerland: ")
destination = input("Enter desired destination somewhere in the neighbouring countries Europe (ES, DE, GB, IT, BE, LU, AT or NE): ")



"""
Check if the destination can be reached directly. If not, calculate the subset of
matching reachable connection stations. These should be within +/ 20° of the
line of sight between home and destination; any station beyond that would lead
to sub optimal connections.
"""

if destination is in list:
    

"""
For each connection station, determine the next possible connection including
travel time, and calculate the percentage of the trip covered when reaching the
connection station, again using line of sight. Moreover, give a travel
recommendation to the user, including the next possible connection and whe re to
search for follow up connections.
"""


"""
Implement a caching mechanism in a query wrapper. Whenever yo u query a
connection and it does not exist, a blacklist should be populated with this
negative information. In case the same connection is queried again, instead of
wasting a network request, th e blacklist should be consulted to inform that no
such connect ion exists.
"""