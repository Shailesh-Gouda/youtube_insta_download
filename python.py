from yt_dlp import YoutubeDL

def download_youtube_video(url):
    try:
        ydl_opts = {
            'format': 'best',
            'quiet': False,
        }
        
        with YoutubeDL(ydl_opts) as ydl:
            print("Downloading video...")
            info = ydl.extract_info(url, download=True)
            print(f"Title: {info.get('title', 'Unknown')}")
            print("Download completed successfully!")

    except Exception as e:
        print("Error:", e)

video_url = input("Enter YouTube video URL: ")
download_youtube_video(video_url)
