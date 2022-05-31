#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 30 09:54:59 2022

@author: piotr
"""
from prog_quit_check import quit_program as qp
from location_connection_url import accese_api as aa

class main_prog():
    
    set_home_location = False
    
    while True:
        #initial console
        #########
        print()
        print('Conections Console')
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
        
        #if yes
        
        
        
        
        
        #if no 
        #check if destination in black listed
        
        #if yes give rout out
        
        #if no 
        #if destiantion in CH or FR give a destination close by (magor city or location)
        #ask for x, y cordinates 
        #find new rout and sugest + save in blacklisted
        
        
        
        # User input to run the program again
        ########
        run_again = bool(input("Woulde you like to search a new connection ('True'/'False')? "))
        if run_again == True:
            set_home_location = bool(input("Would you like to change your home location ('True'/'False')? "))
            continue
        else:
            print("Program closing")
            break
main_prog()
