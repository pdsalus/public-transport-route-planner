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

ssl._create_default_https_context = ssl._create_unverified_context


class main_prog():
    
    set_home_location = False
    
    while True:
        #initial console
        #########
        print()
        print('Welcome to the famous "Connections Console"')
        print("(Input '9999' at any point to quit program)")
        

        
        if not(set_home_location):
            home_location     = input("Please enter your home location in Switzerland: ")
            set_home_location = True
            if qp.check(home_location):
                print("Program closing")
                break
        ####
        #chack if starting location a place that the data bank has 
        
        # if exist continue
        
        if aa.check_if_in_db(home_location):
            print("Your home location is found in our data bank")
        
        # if no
        else:
            print("Your home location is not found in our data bank...\nPlease input a different starting location (e.g. a mayor city near you)")
            set_home_location = False
            continue
        
        
        ####
        destination     = input("Please enter your desired destination somewhere around the borders of Switzerland and France (ES, DE, GB, IT, BE, LU, AT or NE): ")
        if qp.check(destination):
            print("Program closing")
            break
        print()
        #######
        #check if end destiantion in data base 
        #if no
        result_timetable    = {}
        x_destination = 360.0
        y_destination = 360.0
        if aa.conection_check(home_location, destination) == "no connection":
            print("Your Destination is not in the data base")
            
            x_destination   = float(input("Please input the latitude-cordinate of destination. \n As a singluar float number (e.g. soulth is a negative number): "))
            if qp.check(x_destination):
                print("Program closing")
                break
            print()
            
            y_destination    = float(input("Please input the longitude-cordinate \n As a singluar float number (e.g. west is a negative number): "))
            if qp.check(y_destination):
                print("Program closing")
                break
            print()
            
            destination_loc  = (x_destination, y_destination)
            result_timetable = aa.conection_check(home_location, destination_loc)
            
            
            if result_timetable   == "Error home Location not in system":
                print("Data base error, position of home location could bot be found out")
                print("pleas define home location new")
                continue
            
            elif result_timetable == "no conection with triangle found":
                ##########################################
                # input key zity file for each country
                ##########################################
                
                print("No travel sugestion could be found, for the travel between", home_location, "and", destination)
                
                run_again    = input("Woulde you like to search a new connection ('T' for True) ('T'/'F')? ")
                if run_again == 'T':
                    check  = input("Would you like to change your home location ('T' for True) ('T'/'F')? ")
                    if check == 'T':
                        set_home_location = False
                        continue
                    else:    
                        continue
                else:
                    print("Program closing")
                    break
        #if yes
        else:
            result_timetable = aa.conection_check(home_location, destination)
        print(result_timetable)
        
        data1       = result_timetable
        home        = data1['from']['name']
        destination2 = data1['to']['name']
        ##############################
        if x_destination == 360.0:
            destination_loc = (360,360)
        #############################
        c = ConnectionInfo(destination2)
        #### habe cod dazugetan
        
        
        distanz_number = c.show_travel(home, destination2, data1, destination_loc)
        ########
        c.show_connection(5)
        
        ###############################
        if distanz_number != 0:
            ###### blackbox
            io = open("blackbox.json","r")
            blackbox = json.load(io)
            if destination in blackbox.keys():
                json.dump(blackbox, open("blackbox.json","w"))
            else:
                blackbox[destination] = destination2
                json.dump(blackbox, open("blackbox.json","w"))
            ######blackbox
            c.follow_up()
        #########################3
        
        
        # User input to run the program again
        ########
        run_again = input("Woulde you like to search a new connection ('T' for True) ('T'/'F')? ")
        if run_again == 'T':
            check = input("Would you like to change your home location ('T' for True) ('T'/'F')? ")
            if check == 'T':
                set_home_location = False
                continue
            else:    
                continue
        else:
            print("Program closing")
            break

main_prog()
