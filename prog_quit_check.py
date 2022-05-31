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

class quit_program():   # Function to quit at any time if '9999' is entered in the consule
    def check (inp):
        if inp == 9999 or inp == "9999":
            return True
        else:
            return False
