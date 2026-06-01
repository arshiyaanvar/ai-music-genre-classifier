# src/recommend_ai.py

def get_ai_recommendations(genre, top_k=3):

    genre = genre.lower().strip()

    songs_db = {
        "pop": [
            "Blinding Lights - The Weeknd",
            "Levitating - Dua Lipa",
            "Shape of You - Ed Sheeran"
        ],
        "rock": [
            "Bohemian Rhapsody - Queen",
            "Sweet Child O Mine - Guns N Roses",
            "Back In Black - AC/DC"
        ],
        "hiphop": [
            "SICKO MODE - Travis Scott",
            "God's Plan - Drake",
            "HUMBLE - Kendrick Lamar"
        ],
        "classical": [
            "Moonlight Sonata - Beethoven",
            "Four Seasons - Vivaldi",
            "Canon in D - Pachelbel"
        ],
        "blues": [
            "The Thrill is Gone - B.B. King",
            "Sweet Home Chicago - Robert Johnson",
            "Pride and Joy - Stevie Ray Vaughan"
        ],
        "jazz": [
            "So What - Miles Davis",
            "Take Five - Dave Brubeck",
            "Feeling Good - Nina Simone"
        ],
        "metal": [
            "Master of Puppets - Metallica",
            "Paranoid - Black Sabbath",
            "Back In Black - AC/DC"
        ],
        "reggae": [
            "No Woman No Cry - Bob Marley",
            "One Love - Bob Marley",
            "Buffalo Soldier - Bob Marley"
        ],
        "country": [
            "Take Me Home, Country Roads - John Denver",
            "Jolene - Dolly Parton",
            "Ring of Fire - Johnny Cash"
        ],
        "disco": [
            "Stayin Alive - Bee Gees",
            "Night Fever - Bee Gees",
            "Le Freak - Chic"
        ]
    }

    return songs_db.get(genre, ["No recommendations available"])[:top_k]