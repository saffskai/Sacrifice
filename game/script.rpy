# The script of the game goes in this file.
# wife can ask mc about his name, if player didn't check his id, then mc can't or option to tell name isnt available
# Declare characters used by this game. The color argument colorizes the
# name of the character.


define L = Character("???", color = "#b84c44")
define W = Character("Wife", color = "#63a14d")
define slow_dissolve = Dissolve(3.5)

default show_all_hotspots = False
default hallway_visited = False
default bathroom_visited = False
default livingroom_visited = False
default show_all_hotspots_hallway = False


screen hallway_screen():
    key "j" action SetVariable("show_all_hotspots_hallway", not show_all_hotspots_hallway)

    imagemap:
        if show_all_hotspots_hallway:
            idle "hallway_hover.png"
            hover "hallway_hover.png"
        else:
            idle "hallway_idle.png"
            hover "hallway_hover.png"

        hotspot(861, 197, 160, 203) action Jump("photo_closeup")
        hotspot(55, 707, 234, 202) action Jump("bdrmInteract")
        hotspot(483, 235, 129, 154) action Jump("bathroom")
        hotspot(470, 483, 131, 141) action Jump("livingroom")

screen objective():
    frame:
        xalign 0.5 yalign 0.5
        vbox:
            text "your objective:"
            textbutton "search around the room":
                action Return(True)
            text "you can press J to see interactive areas"
               

screen bdrmInteract():
    key "j" action SetVariable("show_all_hotspots", not show_all_hotspots)
    
    imagemap:
        if show_all_hotspots:
            idle "bdrm_hover"
            hover "bdrm_hover"
        else:
            idle "bdrm_idle"
            hover "bdrm_hover"

        hotspot(185, 623, 473, 406) action Jump("open")
        hotspot(1116, 368, 186, 245) action Jump("bedsidetable")
        hotspot(1439, 170, 482, 466) action Jump("window")
        hotspot(0, 116, 182, 880) action Jump("hallway")

label photo_closeup:
    scene bg black
    show wedding portrait at Position(xalign=0.5, yalign=0.3) # replace with your actual image name
    L "{cps=25}..."
    "{cps=25}In the wedding portrait, he notices a young, happy couple. 
    It takes him a moment to realize - the husband looks exactly like him."
    L "{cps=25}“Looks like we fell in love…”{p}“I wonder if this beautiful woman really is my wife.”"
    call screen photo_closeup_return
    return

screen photo_closeup_return():
    textbutton "Go back":
        xalign 0.5
        yalign 0.9
        action Jump("hallway")

screen bathroom_screen():
    textbutton "Go back to hallway":
        xalign 0.5
        yalign 0.9
        background "#0008"
        padding (20, 10)
        action Jump("hallway")

screen livingroom_screen():
    textbutton "Go back to hallway":
        xalign 0.5
        yalign 0.9
        background "#0008"
        padding (20, 10)
        action Jump("hallway")

label hallway:
    if not hallway_visited:
        scene hallway with dissolve
        "{cps=25}Leaving the room, he enters a dimly lit hallway. The walls are plain, painted in a light color, and the floor is lined with clean wooden boards. At the end of the hallway the man finds a few closed doors, one of which he supposedly assumes is the bathroom."
        L "{cps=25}“Some photos on the wall look familiar... but others feel foreign, like someone else's memories.”{p}“I should probably get closer to have a better look.”"
        $ hallway_visited = True
    else:
        scene hallway
    call screen hallway_screen
    "{cps=25}He steps out into the hallway."
    return

label bathroom:
    if not bathroom_visited:
        scene bathroom with dissolve
        "{cps=25}the man stops in front of the bathroom door. With a quiet breath, he pushes it 
        open and steps inside."
        $ bathroom_visited = True
    else:
        scene bathroom
    # Add your room1 screen or interactions here
    "The bathroom..."
    call screen bathroom_screen

label livingroom:
    if not livingroom_visited:
        scene livingroom with dissolve
        "{cps=25}The living room is clean and modest. A small couch sits against one wall with a window, facing a
        low coffee table.{p}Light filters in through the curtains, giving the space a soft, lived-in feel."
        "{cps=25}A few books and magazines are scattered around, but everything seems quietly in place...{p}Then suddenly,
        he hears keys jingling near the entrance of the doorway."
        L "{cps=25}“That must be my wife...{p=1}right?”"
        show hallway with Dissolve(0.5) 
        show wife happy

        L "{cps=25}Holy crap she's real."
        W "“Hello, honey.”"

        $ livingroom_visited = True
    else:
        scene livingroom
    # Add your room2 screen or interactions here
    
    call screen livingroom_screen

label bdrmInteract:
    scene bdrm grey
    hide wedding portrait
    call screen bdrmInteract

label open:
    "{cps=25}He opens the dresser just to find it completely full with clothes."
    L"{cps=25}“What did I expect to see here besides clothes?”"
    jump imagemap_done

label bedsidetable:
    "{cps=25}The nightstand is mostly filled with junk, but the man's attention is drawn to the ID card."
    show id with Dissolve(0.5): 
        xalign 0.5 yalign 0.0
        block:
            linear 0.0 yalign 1.0
            linear 1.0 yalign 0.0
        time 0.5

    $ L.name = "Lowell Johnson"
    L "{cps=25}“Hmm, interesting.”{p}“So my name is Lowell Johnson and I am 35 years old.”{p}
    “A man in his prime!”{p}“Now I at least know what my name is.”"
    jump imagemap_done

label window:
    show window plant
    with Dissolve(0.5)
    "{cps=25}Looking out the window and at the windowsill, the man doesn't notice anything remarkable.
    Except that there's a potted plant, which looked like its pot had recently been replaced."
    jump imagemap_done

# The game starts here.
# give up (something valued) for the sake of other considerations.

label start:

    scene bg black
    "{cps=25} The man wakes up in an unfamiliar place.{p=1.5} He struggles as he gets out of bed, noticing he feels quite sluggish.{/cps} " 
    show bdrm grey
    with slow_dissolve
    "{cps=25}As he looks around he notices that the room is filled with furniture and a 
    kingsized bed, which he finds odd, considering that he lives alone."
 
    call screen objective
    call screen bdrmInteract

label imagemap_done:
    scene bdrm grey
    call screen bdrmInteract
00000000000