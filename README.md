# Pysoda
## _Pygame Zero Plus_


Pysoda is extend of Pygame Zero\
which changelog is freezed since 2018\
https://pygame-zero.readthedocs.io/en/stable/changelog.html

## Features
- Easy as Pygame Zero
- Full Screen Mode => fullscreen() , window()
- Mouse Cursor On/Off => mouse_on(),mouse_off()

## Raad Map
- Scroll & Tiled support
- 2D Physic
- Image Processing (OpenCV)
- AI (Tensorflow)

## Installation
pip install pysoda


## Getting Start
<pre>
change on pygame zero 
    import pgzrun
    pgzrun.go()
to 
    from pysoda import *
    run()
</pre>
https://buildmedia.readthedocs.org/media/pdf/pygame-zero/latest/pygame-zero.pdf


Example
```python
        from pysoda import *
        WIDTH = 300
        HEIGHT = 300
        # Code as Pygame Zero
        def draw():
            mouse_off() # mouse_on() , mouse_off()
            fullscreen() # fullscreen() , window()
            screen.fill((128, 0, 0))
        run()
```

## License

LGPL-3.0 License 



