import yt_dlp

def download_audio(url, output_path="."):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
    }
    ydl_opts['ffmpeg_location'] = r'C:\ffmpeg-2024-08-11-git-43cde54fc1-full_build\bin'
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    # Replace this with the URL of the YouTube video you want to download
    youtube_url = input("Enter the YouTube video URL: ")
    
    # Replace this with the path where you want to save the audio file
    download_path = input("Enter the download path (leave blank for current directory): ") or "."
    
    download_audio(youtube_url, download_path)