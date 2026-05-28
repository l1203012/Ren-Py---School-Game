# The script of the game goes in this file.

# The game starts here.
label start:
    $ fuel     = 100
    $ food     = 100
    $ ammo     = 100
    $ vehicles = 3

    show screen supplies_hud

    # Initial Scene
    scene bg desert_outpost
    with fade

    "Man, real military ops? Nothing like the blockbuster flicks."
    "It's mostly endless hauls across barren nothing, with that nagging itch in the back of your mind that shit's about to hit the fan any second."

    show carter at left
    c "Okay, let's do the briefing."

    show harris at right
    h "Heading north, right?"

    c "Yep. Convoy's snaking through the mountains."

    show diaz at center
    d "That... uh, sounds pretty safe?"

    hide harris
    show farah at right
    f "Safe? Depends on what you're picturing, I guess."

    "Look, the job's straightforward on paper: hustle three vehicles over hundreds of klicks of Iranian dirt to a pickup spot."
    "But yeah, 'simple' plans have a funny way of unraveling fast."

    call show_supplies

    # Choice 1
    menu:
        "How We Roll Out?"
        
        "A) Gun it during the day":
            jump scene_2a
        
        "B) Take it slow, mostly nights":
            jump scene_2b

label scene_2a:
    scene bg desert_outpost_day
    with dissolve
    
    "Daylight makes spotting landmarks a breeze, but hey, if we can see them... they can damn sure see us."

    show diaz at left
    d "This road's giving me the creeps."

    show harris at right
    h "Join the club, kid. Nobody loves it."
    
    jump scene_3

label scene_2b:
    scene bg desert_outpost_night
    with dissolve
    
    "Going dark keeps us off drone radars and prying eyes. Downside? Cliffs, mines, potholes—all sneaky bastards in the pitch black."

    show harris at center
    h "Mountains at night? What a treat."
    
    jump scene_3

label scene_3:
    "Three hours in, and boom—predictable as clockwork. Second rig craps out."

    show harris at right
    h "Transmission's toast."

    show carter at left
    c "Scale of bad?"

    h "Bad. Like, real bad."

    # Choice 2
    menu:
        "Fix It or Ditch It?"
        
        "A) Pull over, patch her up":
            jump scene_4a
        
        "B) Leave it behind, keep moving":
            jump scene_4b

label scene_4a:
    "Halting in enemy turf? Risky as hell. But ditching gear? That bites you later."

    show harris at right
    h "Gimme 20 minutes, tops."

    show diaz at left
    d "Twenty minutes out here feels like forever."
    
    # Logic update: maybe fix takes time but saves vehicle
    # $ fuel -= 5
    
    jump scene_5

label scene_4b:
    show carter at right
    c "We're rolling. Now."

    show diaz at left
    d "That easy?"

    c "Mission first, always."

    "The convoy pushes on, one less truck in tow."
    
    $ vehicles -= 1
    
    jump scene_5

label scene_5:
    "Desert don't give a damn about your schedule. Massive dust wall rolls in—visibility? Gone in seconds."

    show farah at center
    f "This beast could drag on for hours."

    # Choice 3
    menu:
        "Storm Call"
        
        "A) Hunker down, wait it out":
            jump scene_6a
        
        "B) Punch through":
            jump scene_6b

label scene_6a:
    "Safer to chill, sure. But now we're a sitting duck."

    show diaz at left
    d "Waiting sucks."
    
    jump scene_7

label scene_6b:
    "It's like plowing through a sand-filled fog—zero vision, all vibes."

    show harris at right
    h "We eat shit, that's on you."

    show carter at left
    c "Duly noted."
    
    jump scene_7

label scene_7:
    "Later that night, headlights flicker up ahead. Single vehicle, crawling slow."

    show diaz at left
    d "Civilians, maybe?"

    show harris at right
    h "Or maybe not."

    # Choice 4
    menu:
        "What Do We Do?"
        
        "A) Ease up close":
            jump scene_8a
        
        "B) Skirt around it":
            jump scene_8b

label scene_8a:
    "Turns out it's a beat-up truck full of locals. Farah chats 'em up."

    show farah at center
    f "Road ahead got hit yesterday—bombed to hell."

    show carter at left
    c "Handy intel. Thanks."
    
    jump scene_9

label scene_8b:
    "We veer off-road into rough country. Burns extra fuel, chews through supplies."
    
    $ fuel -= 20
    $ food -= 10
    
    jump scene_9

label scene_9:
    "Mountains loom on the horizon finally. Extraction's close—but the path forks."

    # Choice 5
    menu:
        "Pick Your Poison"
        
        "A) Stick to the main highway":
            jump ending_a
        
        "B) Take the twisty mountain track":
            jump ending_b

label ending_a:
    "Highway seems smoother, right? Wrong. Predictable paths are traps."
    "Roadside blast shreds the lead vehicle. Game over."
    
    "Ending: Convoy Lost"
    return

label ending_b:
    "Mountain route drags, but zigzagging throws 'em off. Hours later, we hit the zone."

    show diaz at left
    d "We... we actually pulled it off?"

    show carter at right
    c "Yeah. We did."

    "Sometimes you just gotta zig when they expect a zag."

    "Ending: Mission Complete"
    return
