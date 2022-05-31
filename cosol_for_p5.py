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
            home_location = input("Enter your home location in Switzerland: ")
            set_home_location = True
            if qp.check(home_location):
                print("Program closing")
                break
        ####
        #chack if starting location a place that the data bank has 
        
        # if exist continue
        
        if aa.check_if_in_db(home_location):
            print("Home location found in data bank")
        
        # if no
        else:
            print("Home location not found in data bank, pleas input a diverent starting location (example a magior city close by)")
            set_home_location = False
            continue
        
        
        ####
        destination = input("Enter desired destination somewhere in the neighbouring countries Europe (ES, DE, GB, IT, BE, LU, AT or NE): ")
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
        run_again = bool(input("Woulde you like to search a new conection ('True'/'False')? "))
        if run_again == True:
            set_home_location = bool(input("Would you like to change home location ('True'/'False')? "))
            continue
        else:
            print("Program closing")
            break
main_prog()