from Player import player
import time

player = player()

player.load("song.mp3")
player.play()

time.sleep(10)

player.pause()

time.sleep(3)

player.play()

time.sleep(5)

player.stop()