from pytubefix import YouTube

# Get video URL from user
url = input("Enter YouTube video URL: ")

try:
    # Create YouTube object
    yt = YouTube(url)

    print("Title:", yt.title)

    # Get highest resolution stream
    video = yt.streams.get_highest_resolution()

    print("Downloading...")
    video.download()

    print("Download completed successfully!")

except Exception as e:
    print("An error occurred:", e)
