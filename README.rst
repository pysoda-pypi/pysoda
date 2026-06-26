Pysoda
------

Pysoda is extend of Pygame Zero.

Feature
-------
- Easy as Pygame Zero
- Full Screen Mode => fullscreen() , window()
- Mouse Cursor On/Off => mouse_on(),mouse_off()

Raad Map
--------
- Scroll & Tiled support
- 2D Physic
- Image Processing (OpenCV)
- AI (Tensorflow)

Installation
------------
pip install pysoda


Change from Pygame Zero
-----------------------
    - import pgzrun => from pysoda import *
    - pgzrun.go() => run()

Some examples
-------------
::

    from pysoda import *
    WIDTH = 300
    HEIGHT = 300
    def draw():
        fullscreen()
        screen.fill((128, 0, 0))
    run()

