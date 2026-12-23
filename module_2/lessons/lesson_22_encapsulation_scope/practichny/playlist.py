class Playlist:
    def __init__(self, name):
        self.name = name
        # self.duration = 0
        # self.__songs = []
        self._songs = []

    @property
    def name(self):
        # return self.name
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Playlist name can't be empty")
        self._name = value

    @property
    def duration(self):
        # return sum(seconds for _, seconds in self.__songs)
        return sum(seconds for _, seconds in self._songs)

    def add(self, title, seconds):
        # self.__songs.append((title, seconds))
        self._songs.append((title, seconds))

class PartyPlaylist(Playlist):
    def first_song(self):
        # return self.__songs[0]
        return self._songs[0]

if __name__ == "__main__":

    p = PartyPlaylist("Friday")
    p.add("Song A", 200)
    p.add("Song B", 180)
    print(p.name, p.duration)
    print(p.first_song())

"""
1. AttributeError: can't set attribute 'duration'
Duration it's dynamically parameter, not need separate property.

2. RecursionError: maximum recursion depth exceeded
setter and getter works with _name and need to use _name in the getter and setter

3. AttributeError: 'PartyPlaylist' object has no attribute '_PartyPlaylist__songs'. Did you mean: '_Playlist__songs'?
__ it's crate "private" variable that belong to class and in the subclasses of a class(_Playlist__songs) we get new variables that belong
to subclass(_PartyPlaylist__songs)
"""