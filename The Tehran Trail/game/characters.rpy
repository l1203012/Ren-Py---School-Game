# characters.rpy

# Define the colors for character names
define carter_color = "#c2b280" # Sand/Desert Tan
define diaz_color = "#a2d2ff"   # Pale Blue (Nervous/Newbie)
define harris_color = "#8b4513" # Saddle Brown (Greasy/Mechanic)
define farah_color = "#9370db"  # Medium Purple (Intelligent/Sharp)

# Characters
define c = Character("Carter", color=carter_color)
define d = Character("Diaz", color=diaz_color)
define h = Character("Harris", color=harris_color)
define f = Character("Farah", color=farah_color)

# Narrator (optional, just use "lines" without character)
define narrator = Character(None, kind=nvl) # If you want to use NVL mode for narration
