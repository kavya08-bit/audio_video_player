import vlc

class player:
    
    def __init__(self):
        self.instance = vlc.Instance

        self.player = self.instance.media_player_new()
        
    def load(self, file):
        media = self.instance.media_new(file)
        self.player.set_media(media)

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop() 