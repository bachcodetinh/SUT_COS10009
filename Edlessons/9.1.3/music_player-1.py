import pygame
import sys

# ------------------------------
# Constants
# ------------------------------
WIN_WIDTH = 1280
WIN_HEIGHT = 720

MARGIN_LEFT = 40
MARGIN_TOP = 50

ALBUM_SIZE = 240
ALBUM_GAP = 20

TRACK_X = 580
HEADER_Y = 50
BOTTOM_Y = WIN_HEIGHT - 50
TRACK_START_Y = 95
TRACK_HEIGHT = 35
FONT_SIZE = 20

TOP_COLOR = (47, 74, 99)
BOTTOM_COLOR = (29, 77, 181)
TRACK_COLOR = (207,234,224)
SELECTED_TRACK_COLOR = (212,98,26)

# ------------------------------
# Objects
# ------------------------------
class Album():
    def __init__(self, artist, title, date, genre, image_path, tracks, x, y, size):
        self.title = title
        self.artist = artist
        self.date = date
        self.genre = genre
        self.image_path = image_path
        self.tracks = tracks

        raw_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(raw_image, (size, size))
        self.rect = pygame.Rect(x, y, size, size)

class Track():
    def __init__(self, name, location):
        self.name = name
        self.location = location

# Genre dictionary (replaces Ruby module)
GENRE = {
    "POP": 1,
    "CLASSIC": 2,
    "JAZZ": 3,
    "ROCK": 4
}

# ------------------------------
# Global Variables
# ------------------------------
albums = []
selected_album = None
playing_track = None

# ------------------------------
# Functions
# ------------------------------
# --- Tracks reading ---
def read_track(music_file):
    name = music_file.readline().strip()
    location = music_file.readline().strip()
    return Track(name,location)

def read_tracks(music_file):
    tracks = []
    i = 0
    count = int(music_file.readline().strip())
    while i != count:
        track = read_track(music_file)
        tracks.append(track)
        i += 1
    return tracks

# --- Albums Reading ---
def read_albums(albums_file, albums):
    count = int(albums_file.readline().strip())
    i = 0
    while i < count:
        album = read_album(albums_file, i)
        albums.append(album)
        i += 1

def read_album(album, index):
    artist = album.readline().strip()
    title = album.readline().strip()
    date = album.readline().strip()
    genre= int(album.readline().strip())
    image_path = album.readline().strip()
    tracks = read_tracks(album)

    col = index % 2
    row = index // 2
    x = MARGIN_LEFT + col * (ALBUM_SIZE + ALBUM_GAP)
    y = MARGIN_TOP + row * (ALBUM_SIZE + ALBUM_GAP)

    return Album(artist, title, date, genre, image_path, tracks, x, y, ALBUM_SIZE)

# Initialization
def init():
    global track_font, title_font

    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    pygame.display.set_caption("Sweet Music Player")

    track_font = pygame.font.SysFont('Arial', 18)
    title_font = pygame.font.SysFont('Arial', 24, True)

    return screen

# Put your record definitions here

# Load albums and tracks
def load_albums():
    global albums 
    with open('album.txt', 'r', encoding="utf-8") as album_file:
        read_albums(album_file, albums)
    print(len(albums))

# Draw the artwork on the screen for all the albums
def draw_albums(screen, albums):
    for album in albums:
        screen.blit(album.image, album.rect)

# Detects if a 'mouse sensitive' area has been clicked on
# returns True or False

def area_clicked(leftX, topY, rightX, bottomY):
    # complete this code
    mouse_pos = pygame.mouse.get_pos()
    if (
        mouse_pos[0] >= leftX 
        and mouse_pos[0] <= rightX 
        and mouse_pos[1] >= topY
        and mouse_pos[1] <= bottomY
    ):
        return True
    return False


# Takes a String title and an Integer ypos
# You may want to use the following
def display_track(screen, title, ypos):
    screen.blit(track_font.render(title, True, TRACK_COLOR), (TRACK_X, ypos))


# Takes a track index and an album and plays the Track
def play_track(track, album):
    # complete the missing code
    song_location = album.tracks[track].location
    pygame.mixer.music.stop()
    pygame.mixer.music.load(song_location)
    pygame.mixer.music.play()


# Draw a coloured background using TOP_COLOR and BOTTOM_COLOR
def draw_background(screen):
    # screen.fill(TOP_COLOR)
    for i in range(WIN_HEIGHT):
        ratio = i/WIN_HEIGHT
        red = int(TOP_COLOR[0] + (BOTTOM_COLOR[0]-TOP_COLOR[0])*ratio)
        blue = int(TOP_COLOR[1] + (BOTTOM_COLOR[1]-TOP_COLOR[1])*ratio)
        green = int(TOP_COLOR[2] + (BOTTOM_COLOR[2]-TOP_COLOR[2])*ratio)
        pygame.draw.line(screen,(red, blue, green),(0,i),(WIN_WIDTH,i))
    
# Update
def update():
    pass

# Draws the album images and the track list
def draw(screen):
    # Complete the missing code
    draw_background(screen)
    global albums
    draw_albums(screen, albums)

    if selected_album != None:
        tracks = selected_album.tracks
        screen.blit(title_font.render(selected_album.title, True, TRACK_COLOR), (TRACK_X, HEADER_Y))
        i = 0
        for i in range(len(tracks)):
            if playing_track != None and tracks[i] == playing_track:
                screen.blit(track_font.render(tracks[i].name, True, SELECTED_TRACK_COLOR), (TRACK_X, TRACK_START_Y + TRACK_HEIGHT * i))
            else:
                display_track(screen, tracks[i].name, TRACK_START_Y + TRACK_HEIGHT * i)
    if playing_track != None:
        screen.blit(title_font.render(f'Now Playing: {playing_track.name}', True, TRACK_COLOR), (TRACK_X, BOTTOM_Y))
    pygame.display.flip()


# Mouse Click Handling
def handle_mouse_click():
    global selected_album, albums, playing_track
    for album in albums:
        if area_clicked(album.rect.left, album.rect.top, album.rect.right, album.rect.bottom):
            selected_album = album
    if selected_album != None:
        i = 0
        for i in range(len(selected_album.tracks)):
            left = TRACK_X
            top = TRACK_START_Y + TRACK_HEIGHT * i
            right = WIN_WIDTH - MARGIN_LEFT
            bottom = TRACK_START_Y + TRACK_HEIGHT * i + TRACK_HEIGHT
            if area_clicked(left, top, right, bottom):
                playing_track = selected_album.tracks[i]
                play_track(i,selected_album)
def main():
    # Initialise
    screen = init()
    clock = pygame.time.Clock()

    load_albums()

    # Main Loop
    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    handle_mouse_click()

        # Update Logic
        update()
        # Draw
        draw(screen)
        # Clock tick
        clock.tick(60)


if __name__ == "__main__":
    main()