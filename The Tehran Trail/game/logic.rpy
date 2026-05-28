# logic.rpy

default fuel     = 100
default food     = 80
default ammo     = 70
default vehicles = 3

label show_supplies:
    "Current Supplies:"
    "- Fuel: [fuel]%%"
    "- Food: [food]%%"
    "- Ammo: [ammo]%%"
    "- Vehicles: [vehicles]"
    return