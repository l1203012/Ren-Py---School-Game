# ui_screens.rpy

screen supplies_hud():
    python:
        fuel_color  = "#f00" if fuel  < 20 else "#fff"
        food_color  = "#f00" if food  < 20 else "#fff"
        ammo_color  = "#f00" if ammo  < 20 else "#fff"

    frame:
        xalign 1.0
        yalign 0.0
        xoffset -10
        yoffset 10
        padding (10, 10)
        background Frame(Solid("#00000066"), 4, 4)

        vbox:
            spacing 5
            text "FUEL: [fuel]%"     size 20 color fuel_color
            text "FOOD: [food]%"     size 20 color food_color
            text "AMMO: [ammo]%"     size 20 color ammo_color
            text "VEHICLES: [vehicles]" size 20 color "#fff"
