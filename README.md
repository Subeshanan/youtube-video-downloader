# YouTube Video Downloader

A simple Python application to download YouTube videos using the `pytube` library.

## Requirements

- Python 3.x
- pytube

## Installation

Install the required library:

```bash
pip install pytube
```

## Python Code

```python
from pytube import YouTube

# Enter the YouTube video URL
url = input("Enter YouTube video URL: ")

try:
    yt = YouTube(url)

    print("Title:", yt.title)
    print("Author:", yt.author)

    # Get the highest resolution stream
    video = yt.streams.get_highest_resolution()

    print("Downloading...")
    video.download()

    print("Download completed successfully!")

except Exception as e:
    print("An error occurred:", e)
```

## How to Run

1. Save the code in a file named `youtube_downloader.py`.
2. Open Command Prompt.
3. Navigate to the folder containing the file.
4. Run:

```bash
python youtube_downloader.py
```

5. Paste the YouTube video URL when prompted.
6. The video will be downloaded to the current folder.

## Example

```
Enter YouTube video URL: https://www.youtube.com/watch?v=VIDEO_ID
Title: Example Video
Author: Example Channel
Downloading...
Download completed successfully!
```

## License

This project is free to use for educational purposes.
