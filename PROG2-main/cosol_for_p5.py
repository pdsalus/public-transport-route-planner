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


from prog_quit_check import quit_program as qp
from location_connection_url import accese_api as aa
from connection_info import ConnectionInfo
import ssl
import json

ssl._create_default_https_context = ssl._create_unverified_context       # If the newest version of python is not downloaded


class main_prog():
    
    set_home_location = False
    
    while True:                                                          # Main loop for consule
        print()
        print('Welcome to the famous "Connections Console"')
        print("(Input '9999' at any point to quit program)")             # After each input ther is a check-function to close the program
        
        if not(set_home_location):
            home_location     = input("Please enter your home location in Switzerland: ")      # Asks the home location
            set_home_location = True
            if qp.check(home_location):                                                        
                print("You entered '9999'... The program is closing")
                break
        
        if aa.check_if_in_db(home_location):                               # Checks if the home location exists in the api request
            print("Your home location is found in our data bank")
        
        else:                                                              # If the home locations is not in the api, it requests a new home location
            print("Your home location is not found in our data bank...\nPlease input a different starting location (e.g. a mayor city near you)")
            set_home_location = False
            continue

        destination      = input("Please enter your desired destination somewhere around the borders of Switzerland and France (ES, DE, GB, IT, BE, LU, AT or NE): ")
        if qp.check(destination):
            print("You entered '9999'... The program is closing")
            break
        print()

        result_timetable  = {}                            
        x_destination     = 360.0
        y_destination     = 360.0
        
        if aa.conection_check(home_location, destination) == "no connection":  # Checks if the destination exists in the api request
            print("Your Destination is not in the data base")
            
            x_destination   = float(input("Please input the latitude-cordinate of destination. \n As a singluar float number (e.g. soulth is a negative number): ")) # If the destination is not in the api, it requests the coordinates
            if qp.check(x_destination):
                print("You entered '9999'... The program is closing")
                break
            print()
            
            y_destination    = float(input("Please input the longitude-cordinate \n As a singluar float number (e.g. west is a negative number): "))                 # If the destination is not in the api, it requests the coordinates
            if qp.check(y_destination):
                print("You entered '9999'... The program is closing")
                break
            print()
            
            destination_loc  = (x_destination, y_destination)                       # A tuple with the coordinates of the desired destination
            result_timetable = aa.conection_check(home_location, destination_loc)   # Calls the function up to calculated with the coordinates the traingle function and returns the resulting time table for further use
                                                                                    # If not time table is found, a error message as string returns 
            
            if result_timetable   == "Error home Location not in system":           # Error message appears, because didn't find the coordinates of the home loction 
                print("Data base error, position of home location could bot be found out")
                print("pleas define home location new")
                continue
            
            elif result_timetable == "no conection with triangle found":             # Error message appears, because it didn't find a connection with the traingle calculation 
                print("Unfortunately, we could not find a travel suggestion for the transport between", home_location, "and", destination)
                
                run_again    = input("Woulde you like to search a new connection ('T' for True) ('T'/'F')? ")   # Repeating a new connection search for user
                if run_again == 'T':
                    check    = input("Would you like to change your home location ('T' for True) ('T'/'F')? ")
                    if check == 'T':
                        set_home_location = False
                        continue
                    else:    
                        continue
                else:
                    print("The program is closing")
                    break
        else:
            result_timetable = aa.conection_check(home_location, destination)
        
        data1        = result_timetable               # Preparation for the output of the connections
        home         = data1['from']['name']          
        destination2 = data1['to']['name']
 
        if x_destination    == 360.0:                 # In case there is not x,y coordination inputed
            destination_loc = (360,360)

        c = ConnectionInfo(destination2)              # Calls the connection class for the output               
        
        
        distanz_number = c.show_travel(home, destination2, data1, destination_loc)   # Genrates a nice table output and the % of distance to the destination
        
        c.show_connection(5)                         # Calls the departure time table
        
        if distanz_number != 0:                      # If the there is a remaining distance to the target destination, it starts the black box and saves the connection result inside
            io = open("blackbox.json","r")
            blackbox = json.load(io)
            if destination in blackbox.keys():
                json.dump(blackbox, open("blackbox.json","w"))
            else:
                blackbox[destination] = destination2
                json.dump(blackbox, open("blackbox.json","w"))

            c.follow_up()                            # For the remaining route, the database with the transport websites of the different countries is called, 
                                                     # as recommendation so that the user knows where to look further.        

        run_again = input("Woulde you like to search a new connection ('T' for True) ('T'/'F')? ")  # User input to run the program again
        if run_again == 'T':
            check = input("Would you like to change your home location ('T' for True) ('T'/'F')? ")
            if check == 'T':
                set_home_location = False
                continue
            else:    
                continue
        else:
            print("The program is closing")
            break

main_prog()
