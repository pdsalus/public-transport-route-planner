#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 30 09:54:59 2022
@author: piotr
"""

__author__ = "Piotr Salustowicz, Prenuja Schlatter, Tomic Kristina"
__copyright__ = "Copyright 2022, Team_2"
__credits__ = {"Piotr Salustowicz": ["Class structure", "Generating data for plots"], "Prenuja Schlatter": ["Generating data for plots"], "Tomic Kristina": ["Merging from different files", "Unify code", "Commenting"]}
__license__ = "NO"
__version__ = "1.0"
__maintainer__ = "Tomic Kristina"
__email__ = "tomickri@students.zhaw.ch"
__status__ = "Working"






from prog_quit_check import quit_program as qp
from location_connection_url import accese_api as aa
from connection_info import ConnectionInfo
import ssl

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
            home_location = input("Please enter your home location in Switzerland: ")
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
            print("Your home location is not found in our data bank...\n Please input a different starting location (e.g. a mayor city near you)")
            set_home_location = False
            continue
        
        
        ####
        destination = input("Please enter your desired destination somewhere around the borders of Switzerland and France (ES, DE, GB, IT, BE, LU, AT or NE): ")
        if qp.check(destination):
            print("Program closing")
            break
        #######
        #check if end destiantion in data base 
        #if no
        result_timetable = {}
        if aa.conection_check(home_location, destination) == "no connection":
            print("Your Destination is not in the data base")
            
            x_destination = float(input("Please input the x-cordinate of destination. \n As a singluar float number (e.g. west is a negative number): "))
            if qp.check(x_destination):
                print("Program closing")
                break
            
            y_destination = float(input("Please input the y-cordinate \n As a singluar float number (e.g. south is a negative number)"))
            if qp.check(y_destination):
                print("Program closing")
                break
            
            destination_loc = (x_destination, y_destination)
            result_timetable = aa.conection_check(home_location, destination_loc)
            
            
            if result_timetable == "Error home Location not in system":
                print("Data base error, position of home location could bot be found out")
                print("pleas define home location new")
                continue
            
            elif result_timetable == "no conection with triangle found":
                print("No travel sugestion could be found, for the travel between", home_location, "and", destination)
                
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
        #if yes
        else:
            result_timetable = aa.conection_check(home_location, destination)
        print(result_timetable)
        
        data1       = result_timetable
        home        = data1['from']['name']
        destination = data1['to']['name']
        
        c = ConnectionInfo(destination)
        c.show_travel(home, destination, data1)
        c.show_connection(5)
        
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
