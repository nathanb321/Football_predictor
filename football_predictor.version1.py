# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 13:57:17 2025

@author: brownn2
"""
teams = {
    "Arsenal": {"Rating": 83},
    "Aston_Villa": {"Rating": 78},
    "Bournemouth": {"Rating": 76},
    "Brentford": {"Rating": 75},
    "Brighton": {"Rating": 74},
    "Burnley": {"Rating": 70},
    "Chelsea": {"Rating": 80},
    "Crystal_palace": {"Rating": 77},
    "Everton": {"Rating": 75},
    "Fulham": {"Rating": 75},
    "Leeds_united": {"Rating": 73},
    "Liverpool": {"Rating": 81},
    "Man_City": {"Rating": 84},
    "Man_United": {"Rating": 79},
    "Newcastle": {"Rating": 78},
    "Nottingham_Forest": {"Rating": 76},
    "Sunderland": {"Rating": 75},
    "Spurs": {"Rating": 79},
    "West_Ham": {"Rating": 76},
    "Wolves": {"Rating": 72}
}

choice_1 = input("Enter first football team: ")
choice_2  = input("Enter second football team: ")

if teams[choice_1]["Rating"] > teams[choice_2]["Rating"]:
    print(f"{choice_1} should win")
elif teams[choice_1]["Rating"] < teams[choice_2]["Rating"]:
    print(f"{choice_2} should win")
else:
    print("It's a draw")
