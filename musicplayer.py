import flet as ft
import flet_audio as fta

def main(page: ft.Page):
    page.title = "Music Player"
    page.padding = 35
    page.bgcolor = ft.Colors.BLUE_GREY_900
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER 
    
    songs = [
        {"file": "You.mp3", "cover": "images/you.jpg", "title": "You (feat. Travis Scott)", "artist": "Don Toliver feat. Travis Scott"},
        {"file": "Manchild.mp3", "cover": "images/manchild.jpeg", "title": "Manchild (Lyrics)", "artist": "Sabrina Carpenter"},
        {"file": "From The Start.mp3", "cover": "images/laufey.png", "title": "From The Start", "artist": "Laufey"},
        {"file": "DtMF.mp3", "cover": "images/dtmf.jpg", "title": "DtMF", "artist": "Bad Bunny"},
        {"file": "The Spins.mp3", "cover": "images/macmiller.jpg", "title": "The Spins (Lyrics)", "artist": "Mac Miller"},
    ]

    index = 0
    playing = False
    audio = fta.Audio(src=f"songs/{songs[index]['file']}")
    page.services.append(audio)
    
    #page
    song_title = ft.Text(songs[index]['title'], size=25, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
    song_artist = ft.Text(songs[index]['artist'], size=16, color=ft.Colors.GREY_400, italic=True)
    album_cover = ft.Image(src=songs[index]['cover'], width=200, height=200, fit=ft.BoxFit.CONTAIN)
    
    def update_song():
        audio.src = f"songs/{songs[index]['file']}"
        song_title.value = songs[index]['title']
        song_artist.value = songs[index]['artist']
        album_cover.src = songs[index]['cover']
        page.update()
    
    #buttons
    async def toggle(e):
        nonlocal playing
        if playing:
            await audio.pause()
            btn.icon = ft.Icons.PLAY_ARROW
        else:
            await audio.play()
            btn.icon = ft.Icons.PAUSE
        playing = not playing
        page.update()
    
    async def next_song(e):
        nonlocal index
        index = (index + 1) % len(songs)
        update_song()
        if playing:
            await audio.play()
    
    async def prev_song(e):
        nonlocal index
        index = (index - 1) % len(songs)
        update_song()
        if playing:
            await audio.play()
    
    btn = ft.IconButton(ft.Icons.PLAY_ARROW, icon_size=50, on_click=toggle, icon_color=ft.Colors.WHITE)
    prev_btn = ft.IconButton(ft.Icons.SKIP_PREVIOUS, icon_size=40, on_click=prev_song, icon_color=ft.Colors.WHITE)
    next_btn = ft.IconButton(ft.Icons.SKIP_NEXT, icon_size=40, on_click=next_song, icon_color=ft.Colors.WHITE)
    
    page.add(
        album_cover,
        ft.Container(height=20),
        song_title,
        song_artist,
        ft.Container(height=20), 
        ft.Row([prev_btn, btn, next_btn], alignment=ft.MainAxisAlignment.CENTER)
    )

ft.run(main)