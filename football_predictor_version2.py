# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 11:13:55 2025

@author: brownn2
"""

teams = {
    "Arsenal": {"Rating": 83, "Key injuries":1},
    "Aston_Villa": {"Rating": 78, "Key injuries":2},
    "Bournemouth": {"Rating": 76, "Key injuries":3},
    "Brentford": {"Rating": 75, "Key injuries":2},
    "Brighton": {"Rating": 74, "Key injuries":1},
    "Burnley": {"Rating": 70, "Key injuries":4},
    "Chelsea": {"Rating": 80, "Key injuries":3},
    "Crystal_palace": {"Rating": 77, "Key injuries":1},
    "Everton": {"Rating": 75, "Key injuries":2},
    "Fulham": {"Rating": 75, "Key injuries":1},
    "Leeds_united": {"Rating": 73, "Key injuries":3},
    "Liverpool": {"Rating": 81, "Key injuries":2},
    "Man_City": {"Rating": 84, "Key injuries":3},
    "Man_United": {"Rating": 79, "Key injuries":1},
    "Newcastle": {"Rating": 78, "Key injuries":1},
    "Nottingham_Forest": {"Rating": 76,"Key injuries":2},
    "Sunderland": {"Rating": 75, "Key injuries":2},
    "Spurs": {"Rating": 79, "Key injuries":3},
    "West_Ham": {"Rating": 76, "Key injuries":5},
    "Wolves": {"Rating": 72, "Key injuries":1}
}


choice_1 = input("Enter first football team: ")
choice_2  = input("Enter second football team: ")

rating_1 = teams[choice_1]["Rating"] - (teams[choice_1]["Key injuries"] * 0.5)
rating_2 = teams[choice_2]["Rating"] - (teams[choice_2]["Key injuries"] * 0.5)

if rating_1 > rating_2:
    print(f"{choice_1} should win")
elif rating_1 < rating_2:
    print(f"{choice_2} should win")
else:
    print("It's a draw")