from pathlib import Path
from pytube import YouTube
import  instaloader 
def download_instagram_post(url):
    try:
        L = instaloader.Instaloader()
        post = instaloader.Post.from_shortcode(L.context, url.split("/")[-2])
        L.download_post(post, target=post.owner_username)
        print(f"Download completed successfully! Saved to: {post.owner_username}")

    except Exception as e:
        print("Error:", e)

def download_youtube_video(url):
    try:
        yt = YouTube(url)
        print("Title:", yt.title)

        stream = yt.streams.get_highest_resolution()
        output_dir = Path.cwd()
        stream.download(output_path=str(output_dir))

        print(f"Download completed successfully! Saved to: {output_dir}")

    except Exception as e:
        print("Error:", e)

video_url = input("Enter YouTube video URL: ")
download_youtube_video(video_url)
video_url = input("Enter Instagram post URL: ")
download_instagram_post(video_url)
