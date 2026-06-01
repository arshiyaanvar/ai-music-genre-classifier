import urllib.parse

def get_youtube_recommendations(genre):
    try:
        query = f"{genre} songs playlist"
        query_encoded = urllib.parse.quote(query)
        
        url = f"https://www.youtube.com/results?search_query={query_encoded}"
        
        return url
    except Exception as e:
        print("Error generating recommendation:", e)
        return None