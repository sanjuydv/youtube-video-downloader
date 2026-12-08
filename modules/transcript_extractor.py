"""
Extract available subtitles/transcript from the YouTube video using the yt_dlp.

""" 

import os
# Provides tools for working with file paths and listing files in folders.
# import array
import html
# Used to convert HTML character codes (like &amp; or &#39;) back into normal text (&, ').
import tempfile
# Creates a temporary folder that automatically deletes itself once the code block finishes.
import yt_dlp 
# The library used to connect to YouTube and download metadata/subtitles.
import re
# Regular expressions module used to strip formatting tags from the subtitle text.


# This helper function takes a raw .vtt subtitle file and turns it into clean, readable plain text.
def clean_vtt_transcript(file_path):
    """
    Read VTT subtitle files and remove the timestamps, comma formatting tags, and the duplicate consecutive lines.

    """ 

    with open(file_path,"r",encoding="utf-8-sig") as file:
        content= file.read()

        # Splits that string into a list of individual lines
        lines= content.splitlines() 
        transcript_lines= []

        previous_line=""
        # Tracks the last saved line 
        # so consecutive duplicate captions 
        # (common in auto-generated YouTube subtitles) 
        # can be skipped.

        # Loops through every line in the file one by one.
        for line in lines:
            line =line.strip()

            # Ignore blank lines and the VTT header. 
            # Skips empty lines and the standard WEBVTT file header.
            if not line or line =="WEBVTT":
                continue

            #Ignore timestamp 
            if "-->" in line:
                continue

            # Ignore subtitle numbering. 
            if line.isdigit():
                continue

            # Remove HTML tags. 
            # Uses regex to strip out inline VTT/HTML tags 
            # like <c>, <i>, or timestamp tags (<00:00:01.200>).
            line = re.sub(r"<[^>]+>","",line)

            # Decode special HTML character. 
            # Converts encoded entities like &gt; or &#39; into > or '.
            line = html.unescape(line) 

            # Remove speaker tags, such as {speaker 1] 
            line = line.strip()

            # Avoid consecutive duplicate subtitle lines. 
            if line and line !=previous_line:
                transcript_lines.append(line)
                previous_line = line 

    return " ".join(transcript_lines) 
    # Joins all cleaned lines together into a single paragraph 
    # separated by spaces.



def extract_transcript(video_url):
    """

Extract the available English transcript from  YouTube URL

Return:

Dictionary containing video title, URL, 
language, and transcript

""" 
    # Checks if the input URL is empty or just spaces.
    if not video_url or not video_url.strip():
        raise ValueError("Please enter a valid YouTube URL.") 
        # Stops immediately with a clear error message 
        # if no URL was provided.


    # Creates a temporary directory and stores its path in temp_folder.
    # Everything inside is automatically deleted when the with block exits.
    with tempfile.TemporaryDirectory() as temp_folder:

        options = {

                    "skip_download": True,
                    "writesubtitles": True,
                    "writeautomaticsub": True,
                    "subtitleslangs": ["en" , "en-US","en-GB"],
                    "subtitlesformat": "vtt/best", 
                    # Saves the downloaded subtitle file inside temp_folder 
                    # named after the video ID
                    "outtmpl":os.path.join(
                        temp_folder,"%(id)s.%(ext)s" 
                    ),
                    "quiet":True, # suppresses console logs
                    "no_warnings":True, # Hides warning messages from yt_dlp
                    "noplaylist":True
                    # Ensures only the single video is processed even if the URL 
                    # includes a playlist parameter

                }

        try:
            with yt_dlp.YoutubeDL(options) as ydl: # Initialize `yt_dlp` with your settings. 
                # Fetches video metadata and downloads the subtitle file (download=true) 
                # is required to write the subtitle files, even when "skip_download": True is set).
                info =ydl.extract_info( 
                    video_url.strip(),
                    download=True
                )
                
                # Extract the video's title from the metadata dictionary. 
                video_title =info.get(
                    "title","Youtube Video")

            # Scan the stem folder using os.listdir
            # and build a list of full file paths ending in .vtt
            subtitles_files= [
                os.path.join(temp_folder,name)
                for name in os.listdir(temp_folder)
                if name.lower().endswith((".vtt"))
                ]

            # Raises a runtime error if no .vtt files were downloaded. 
            if not subtitles_files:
                raise RuntimeError(
                    "No English subtitles were found for this video." 
                )

            #Prefer an English subtitle file. 
            # Sorts the found .vtt file so that any file containing .en. comes first. 
            # (False sorts before True)
            # Breaking ties by shortest filename 
            subtitles_files.sort(
                    key=lambda path: ( 
                        ".en." not in os.path.basename(path).lower(),
                        len(path)
                    )
                ) 

            # Passes the top-priority .vtt file into your cleaning function. 
            transcript =clean_vtt_transcript(
                subtitles_files[0]
            )

            # Checks that the clean transcript is not blank. 
            if not transcript.strip():
                raise RuntimeError(
                    "The extracted transcript is empty. "
                )


            return {
                        "title": video_title,
                        "video_url": video_url,
                        "language": "English",
                        "transcript": transcript
                }
            
        except Exception as error:
            raise RuntimeError(
                f"transcript exception field: {error}"
            ) from error

# Runs only when you execute this file directly, 
# rather than importing it from app.py. 
if __name__=="__main__":
    extract_transcript('https://www.youtube.com/watch?v=eojIFdm3WwE&pp=ygUhc3RlcCBieSBzdGVwIGd1aWRlIG9uIHdpc3BlciBmbG93')

                             




