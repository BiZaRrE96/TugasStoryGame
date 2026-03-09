# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

##define e = Character("Eileen")

define god = Character("???")

# define pl = Character("Placidia")
# define ar = Character("Ariantes")
define sk = Character("Skleros")
# define gl = Character("Galla")
define pu = Character("Pulcheria")


# define ms = Character("Mechanoids")
# define m1 = Character("Mechanoid 1")
# define m2 = Character("Mechanoid 2")

transform cross_screen_with_random_offset(move_time=0.75, x_jitter=0, y_jitter=120):
    xalign -0.2
    yalign 0.5
    xoffset renpy.random.randint(-x_jitter, x_jitter)
    yoffset renpy.random.randint(-y_jitter, y_jitter)
    # max delta = 0.50
    pause renpy.random.random()
    linear (move_time + ((renpy.random.random()-0.5)*0.50)) xalign 1.2

transform rotate_cw_90:
    rotate 90
    zoom 1.5

transform notTalking(duration=0.3):
    yalign 0.5
    matrixcolor BrightnessMatrix(0)
    # parallel:
    #     ease duration yalign 1.0
    parallel:
        ease duration matrixcolor BrightnessMatrix(-0.25)

transform Talking(duration=0.3):
    yalign 0.60
    matrixcolor BrightnessMatrix(-0.25)
    # parallel:
    #     ease duration yalign 0.0
    parallel:
        ease duration matrixcolor BrightnessMatrix(0)

# The game starts here.

label start:
    call intro
    call arrive
    call fight_cinematic

    "==END=="

    return

label intro:

### START OF INTRO
    scene bg intro citadel:
        matrixcolor BrightnessMatrix(-1)

    play sound "migraine.mp3"

    show pulcheria casual:
        xalign 0.5
        matrixcolor BrightnessMatrix(-0.75) * SaturationMatrix(0.0)
    with Fade(0.5, 0.5, 1.0, color='#FFFFFF')

    pause 1.5

    pu "It was about one year ago..."

    show pulcheria casual:
        parallel:
            easeout 1.5 ycenter 0.65
        parallel:
            easeout 1.5 zoom 0.75
        parallel:
            easeout 1 matrixcolor BrightnessMatrix(-0.5) * SaturationMatrix(0.25)
    pause 1.0
    show bg intro citadel:
        easein 1.0 matrixcolor BrightnessMatrix(0)

    play music "gloom.mp3"

    "I remember the hard times when we stayed at the citadel"

    "How i never belonged anywhere, just slaves to a war fed and given a room to work"

    "Some got too good at killing people from afar, some from upfront"

    "But i always dreamt of something else..."

    "Fuck the system! If i wanted to fight for something"

    "It will be something thats mine..."

    "Built from the sweat of blood of me and my comrades"

    "..."

    "I almost gave up on that dream."

    show bg intro citadel:
        easein 1.0 matrixcolor BrightnessMatrix(-0.75)

    "But one day, when i was doing drugs, a thought came to me"

    god "It is finally your time, my child..."

    "!!!"

    god "I give you the option of greater peril, as the price of greater happiness"

    god "... you will remember and walkthrough the promises you have made in another life."

    # Intinya ini untuk merbaikin loophole kenapa beberapa Ishmuti pureblood mau dateng
    # Dan bantuin Nexagan kita

    "Wow..."

    "'I don't know what they put in these drugs nowadays'
    was what i thought when i heard this
    "

    show bg intro escape-bay:
        easein 1.0 matrixcolor BrightnessMatrix(0)
    with dissolve

    "But when i knew 4 other soldiers heard the same 'dream', I decided it was real"

    # Ganti scene roket

    "And so we flew off, though we had to leave some friends behind, I would make sure that their lives did not go to waste..."

### END OF INTRO

    return

label arrive:

    # Rimworld - Amidst nowhere
    play music "rimworld_calm.mp3"
    scene rimworld desolate
    with fade

    show pulcheria casual:
        xalign 0.5
        yalign 1.0
        ycenter 0.65
        xcenter 1.25
        easeout 1.0 xcenter 0.75

    pause

    "Barren lands with debris go as far as the eyes can see"

    "A very different scenery from that in the citadel"

    "And the grounds that will become our home from now on..."

    scene rimworld plains
    with dissolve

    pause 1.0

    scene rimworld base
    with dissolve

    pause 1.0

    "Thus we built a humble home together"

    "Got comfortable with our suroundings"

    "And learned of the hostile inhabitants of this world"

    #Show mechanoids
    pause 0.5

    "Many rogue mechanoids and hostile robots had come to disturb our peace"

    "Once every few days, but always defeated at the end"

    "Even against the largest threats, we could prevail"

    "And i dont intend for that fact to change"

    window hide
    with dissolve

### SPLIT HERE
    jump raid

label raid:

    stop music

    play sound "ShuttleArriving.mp3"

    scene rimworld incoming
    with Dissolve(2.0)

    pause 1.5

    play sound "Explode.mp3"

    pause 1.5

    # Play raid SFX alongside explosion on a different channel.
    play audio "raid sfx.mp3"

    pause 2.5

    play music "rimworld_raid.mp3"

    pause

    scene rimworld base
    with dissolve

    show raid start:
        zoom 0.75
        xalign 0.5
        yalign 0.4
        xcenter 0.5
        ycenter 0.5

    window show
    with dissolve

    play sound "Pulcheria/TakenDamage1.mp3"
    pu "This is bad... They're destroyed our turrets"

    window hide
    with dissolve

    hide raid start
    with dissolve

    pause 0.25

    show raid base with dissolve:
        zoom 2
        xalign 0.5
        yalign 0.5
        xcenter 0.5
        ycenter 0.5

    pause 0.5

    window show
    with dissolve

    play sound "Skleros/Moving1.mp3"
    sk "Aye, good thing we have this big autocannon turret no?"

    show raid base:
        # Initial state
        zoom 2
        xalign 0.5
        yalign 0.5
        xcenter 0.5
        ycenter 0.5
        # Animate cinematic pan + zoom to the new framing.
        ease 1.4 zoom 1.25 xcenter 0.25 ycenter 0.5

    pause 1.0

    # Reset character transforms/state before dialogue blocking.
    hide pulcheria
    hide skleros

    show pulcheria crouching:
        #notTalking
        yalign 0.5
        xcenter 0.6
        zoom 0.65
        notTalking

    show skleros casual:
        #notTalking
        xcenter 0.85
        zoom 0.75
        notTalking

    show pulcheria crouching:
        Talking

    play sound "Pulcheria/TakenDamage3.mp3"
    pu "... looks like it will be useless though"

    show pulcheria crouching:
        notTalking

    play sound "ShotChargeRifle_1d.mp3" volume 0.75
    $ renpy.pause(0.5, hard=True)
    show charge_projectile as cp1 at rotate_cw_90, cross_screen_with_random_offset()
    play sound "ShotChargeRifle_1d.mp3" volume 0.75
    $ renpy.pause(0.5, hard=True)
    show charge_projectile as cp2 at rotate_cw_90, cross_screen_with_random_offset()
    play sound "ShotChargeRifle_1d.mp3" volume 0.75
    $ renpy.pause(0.5, hard=True)
    show charge_projectile as cp3 at rotate_cw_90, cross_screen_with_random_offset()

    "*BANG BANG BANG*"

    "Bullets fly by us as our turrets are outranged by their long range weapons"

    show skleros casual:
        Talking

    play sound "Skleros/TakenDamage3.mp3"
    sk "Tsk... seems like we're out-ranged "

    sk "Well, what are we waiting for?"

    play sound "Skleros/Attack3.mp3"
    sk "I say you and i finish this like always yeah?"
    show skleros casual:
        notTalking

    show pulcheria crouching:
        Talking

    play sound "Pulcheria/Moving2.mp3"
    pu "... fine."

    show pulcheria crouching:
        notTalking

    "Skleros was always the kind that beats things up first and asks questions later"

    "We did manage to get a rare super sword... so we might as well use it."

    show pulcheria crouching:
        Talking

    play sound "Pulcheria/Attack5.mp3"
    pu "lets go!"
    return

label fight_cinematic:
    # stop music fadeout 0.5
    # play music "rimworld_raid.mp3" if_changed
    stop sound
    stop music
    # Empty out the previous scene and hide dialogue UI for a full-screen cutscene.
    window hide
    scene black
    with fade

    # Play the fight movie.
    $ renpy.movie_cutscene("movie/mechanoid fight.webm")

    play audio "GameStartSting.mp3"
    $ renpy.pause(4.0, hard=True)
    stop sound fadeout 1.5


    play sound "Skleros/TakenDamage5.mp3"
    sk "Oww..."

    "And so another combat stopped, and our colony continues to grow..."

    "..."

    play audio "God/Despair.mp3"
    scene looming threat with fade

    pause 2.0

    play music "gloom.mp3" fadein 1.5

    play sound "God/God 1.mp3"

    god "I see you have grown strong..."

    god "But there road ahead is still far"

    window hide
    with dissolve

    show aya masked:
        xalign 0.5
        ycenter 0.65
        zoom 2
        alpha 0.0
        parallel:
            easeout 1.5 zoom 1.25
        parallel:
            easeout 1.2 alpha 1.0

    pause 0.5

    window show
    with dissolve

    play sound "God/God 2.mp3"
    god "I wonder if you could fullfill your promise..."

    god "Your story starts now..."

    # Fade out to black

    return
