#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 30 09:54:59 2022

@author: piotr
"""
from prog_quit_check import quit_program as qp

class main_prog():

    while True:
        #initial console
        #########
        print()
        print('Conections Console')
        print("(Input '9999' at any point to quit program)")
        
        start_location = input("Enter name of your starting location: ")
        if qp.check(start_location) == True:
            print("Program closing")
            break
        ####
        #chack if starting location a place that the data bank has 
        
        # if exist continue
        starting_location_check = True #has to be coded
        
        if starting_location_check == True:
            print("Starting location found in data bank")
        
        # if no
        print("Starting location not found in data bank, pleas input a diverent starting location (example a magior city close by)")
        continue
        
        
        ####
        destination = input("Enter name of desired destination (destinations in country's options CH, FR and neighbouring countries: ES, DE, GB, IT, BE, LU, AT or NE): ")
        if qp.check(destination) == True:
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
            continue
        else:
            print("Program closing")
            break
main_prog()