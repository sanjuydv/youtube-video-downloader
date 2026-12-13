# -*- coding: utf-8 -*-

"""YouTube Video Downloader Desktop Application.

This module provides a modern graphical user interface (GUI) built with
CustomTkinter to download YouTube videos locally using yt-dlp. It utilizes
multithreading to keep the interface responsive during network downloads.

Prerequisites:
    - pip install yt-dlp customtkinter
    - Deno runtime installed (required by yt-dlp for YouTube JS challenges)
"""

import threading 
# Allows by running the background tasks (like downloading) separately from the main user interface, so the app doesn't freeze. .
# import tkinter as tk
# Imports standard Python 
# GUI tools - 
# Specifically  filedialog, which opens your computer's native "select folder" window 
import os
from tkinter import  filedialog
import customtkinter as ctk
#Imports a modern wrapper around the TKInter that adds rounded corners, dark mode, and a sleek widget. 
import yt_dlp
#Imports the core engine responsible for extracting and downloading the videos from YouTube. 


from modules.transcript_extractor import extract_transcript
from modules.ai_summarizer import generate_summary
from modules.pdf_generator import generate_pdf

# Configure the global visual theme for the application window
ctk.set_appearance_mode("dark") # Options: "System","Dark","Light"
# Forces the app into the dark mode (regardless of your Windows/Mac system setting). 
ctk.set_default_color_theme("blue") # Options:"blue","green","dark- blue" 
# Set the accent color of buttons and progress bar to blue. 

class YouTubeDownloaderApp(ctk.CTk):
    """Main application window class for the YouTube video downloader 
    
        Inherits from customtkinter.CTk, to create the root window and manages 
        all UI widgets, user interactions, and background download threads. 
     
    """

    # The constructor method that runs automatically when the app starts.
    def __init__(self):
        """Initialize the main window, layout widgets, and state variables."""
        super().__init__()
        # Initializes the parent CTK window behind the scenes. 

        # ---window configuration--- 
        self.title("YouTube video downloader") 
        self.geometry("540x440")
        # sets the window size to 540 pixels wide by 340 pixels tall.
        self.resizable(False,False) # Prevents resizing to keep layout clean. 

        # Variable to store the user's chosen destination directory path
        self.save_path = ""

        # ---UI Widget Setup
        # 1. Header Title

        self.header_label =ctk.CTkLabel(
            self,text="Yutube Video Downloader", font =("Segoe UI",20,"bold")
        )

        # City level: creates static text. paddy = (20, 15) adds 20px of empty space above it and 15px below it. 
        self.header_label.pack(pady=(20,15))

        self.url_entry = ctk.CTkEntry(
            self,
            width=460,
            height=38,
            placeholder_text="Paste Yutube video URL here..."
        )
        #CTkEntry: creates a single-line text input box. `.placeholder_text` shows faint helper text until the user types or pastes a link. 
        self.url_entry.pack(pady=10)

        self.folder_frame = ctk.CTkFrame(self,fg_color="transparent")
        self.folder_frame.pack(pady=10,fill="x",padx=40)

        self.folder_btn= ctk.CTkButton(
            self.folder_frame,
            text="Choose Folder",
            width=130,
            command=self.select_folder,
            # Connects the button click to the `select_folder` function. (Note: no parentheses() are used so it doesn't run immediately.) 
        )
        self.folder_btn.pack(side="left")

        self.folder_label= ctk.CTkLabel(
            self.folder_frame,
            text="No Folder Selected", 
            text_color="gray",
            anchor="w",
        )

        self.folder_label.pack(side="left",padx=(12,0),fill="x",expand=True)

        self.progress_bar= ctk.CTkProgressBar(self,width=460)
        self.progress_bar.set(0)
        # Custom TKinter progress bars operate on a scale 
        # from 0.0 (0%) to 1.0 (100%). Setting it to zero 
        #   ensures it starts completely empty. 

        self.progress_bar.pack(pady=(15,5))

        self.status_label=ctk.CTkLabel(
            self,
            text="Ready to download",
            text_color='lightgray',
            )
        # Displays the real-time feedback (errors, percentage, or completion message). 
        self.status_label.pack(pady=5)

        self.download_btn=ctk.CTkButton(
            self,
            text="Download Video",
            width=200,height=40,
            font=("Segoe UI",14,"bold"),
            command=self.start_download_thread,
        )
        self.download_btn.pack(pady=(10,20))

        self.notes_btn = ctk.CTkButton(
            self,
            text="Generate Notes PDF",
            width=200,
            height=40,
            font=("Segoe UI",14,"bold"),
            command =self.start_notes_thread
        )

        # self.notes_btn.pack(pady=5)
        self.notes_btn.pack(pady=(0,20))


    def start_notes_thread(self):
 
        url =self.url_entry.get().strip()

        if not url:
            self.status_label.configure(
                text="Please enter Yutube URL"
            )
            return

        self.notes_btn.configure(state="disabled")
    
        thread = threading.Thread(
            target =self.generate_notes,
            args =(url,),
            daemon=True
         )

        thread.start()

    def generate_notes(self, url) :
        try:

            self.after(
                0,
                lambda:self.status_label.configure(
                    text = "Extracting Transcript..." 
                )
            )

            print("Step 1: Calling extract_transcript()")
            video_data = extract_transcript(url)
            print("Step 2: Transcript extraction completed")
            print(video_data)
            # video_data =extract_transcript(url) 
            self.after(
                0,
                lambda: self.status_label.configure(
                    text="Generating AI Summary..."
                )
            )


            summary_data = generate_summary(
                transcript=video_data["transcript"],
                video_title=video_data["title"]
            )

            self.after(
                0,
                lambda:self.status_label.configure(
                    text ="Generating PDF..."
                )
            )

            output_folder=(
                self.save_path
                if self.save_path
                else "summaries")

            pdf_path= generate_pdf(
                summary_data,
                output_folder =output_folder
            )

            self.after(
                0,
                lambda:self.progress_bar.set(1.0)
            )

            self.after(
                0,
                lambda: self.status_label.configure(
                    text =f"PDF Created : {pdf_path}",
                    text_color="#2CC985"
                )
            )

        except Exception as e:

            import traceback
            traceback.print_exc()
            error_msg =str(e)

            self.after(
                0,
                lambda msg=error_msg: self.status_label.configure(
                    text =f"Error : {str(e)}",
                    texgt_color="#FF5555"   
                )
            )

        finally:
            self.after(
                0,
                lambda: self.notes_btn.configure(
                    state="normal"
                    )
            )


    def select_folder(self):
        folder = filedialog.askdirectory()
        # This opens your OS folder browser.
        # If you pick a folder, it returns a string like `C:/users/Alex/downloads/videos`. 
        # If you click Cancel, it returns "". 
        if folder:
            self.save_path=folder
            display_text= (
                folder if len(folder)<42 else "..." +folder[-39:]
            )
            """
                If a path is 55 characters long (e.g., "C:/Users/Alex/Documents/Projects/2026/YouTube_Downloads"), 
                len(folder) < 42 is False. folder[-39:] grabs the last 39 characters and adds "..." in front, 
                turning it into:
                ...ments/Projects/2026/YouTube_Downloads" so it never overflows off the edge of the window.
            """

            self.folder_label.configure(text=display_text,text_color="white")

    def progress_hook(self,d):
        if d["status"] == "downloading":
            total=d.get("total_bytes") or d.get("total_bytes_estimate")
            downloaded=d.get("downloaded_bytes",0)
            if total:
                percent = downloaded / total
                self.after(0,lambda:self.progress_bar.set(percent))
                self.after(0,lambda:self.status_label.configure(
                    text=f"Downloading....{percent *100:.1f}%",
                    text_color="#3b8ed0",
                ))
                # Suppose a video is 100,000,000 bytes (100 MB) and 25,500,000 bytes have downloaded so far:
                # � percent = 25500000 / 100000000 \(\rightarrow \) 0.255 (passed to progress_bar.set()).
                #� f"{percent * 100:.1f}%" \(\rightarrow \) "25.5%" (formatted to 1 decimal place for the label).

        elif d["status"] =="finished":
            self.after(0,lambda:self.progress_bar.set(1.0))
            self.after(0,lambda:self.status_label.configure(
                text="Processing File...",text_color="orange"
            ))

    def start_download_thread(self):
        url =self.url_entry.get().strip()
        # Grab the text from the URL box and remove the accidental leading slash and trailing spaces.

        # If either URL or folder is missing , the label turns red, 
        # and return stops the function immediately before any download starts. 
        if not url:
            self.status_label.configure(text="Please paste a valid destination folder",text_color="#FF5555")
            return

        if not self.save_path:
            self.status_label.configure(
                text="Please select a destination folder",text_color="#FF5555")
            return

        # Disable the button during download so the user doesn't click twice. 
        self.download_btn.configure(state="disabled")    
        self.progress_bar.set(0)
        self.status_label.configure(
            text="Starting download...",text_color="lightgray")
        # Grays out the button so the user can't accidentally click it five 
        # times and start five overlapping downloads. 


        #Creates a background worker to run 
        #self.download video (URL, self.save path).     
        thread =threading.Thread(
            target=self.download_video,
            args=(url,self.save_path),daemon=True
        )
        # Setting daemon=True ensures that if you 
        # close the app window mid-download, the background threads dies cleanly 
        # instead of hanging in the memory. 
        thread.start()

    # "format":"best" Tells yt-dlp to pick the highest-quality 
    # single file that already contains 
    # both video and audio 
    # (avoiding the need to merge a separate stream with Change FFmpeg). 

    # "outtmp1" [output template] 1: uses placeholder to name the file automatically. 
    def download_video(self,url,save_path):
        ydl_opts ={
            "format":"18/best[acodec!=none][vcodec!=none]",
            "outtmpl":os.path.join(save_path, "%(title)s.%(ext)s"),
            "progress_hooks":[self.progress_hook]       ,
        }
        #Try: runs the download. If it finishes without errors, the status turns green. 
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])    
            self.after(0,lambda: self.status_label.configure (
                text="Video downloaded successfully!", text_color="#2CC985"
            ),
            )
        # Except : If anything fails (example: no internet, internet, private video, or invalid link), 
        # it catches the error and displays the first 55 characters, so 
        # long technical errors don't break the layout. 
        except Exception as e:
            self.after(0,lambda:self.status_label.configure(
            text=f"Error :{str(e)[:55]}...",text_color='#FF5555'
            ),
            )

        # Runs no matter what (whether the download succeeded or crashed) 
        # to re-enable (state = "normal") the download button for the next video. 
        finally:
            self.after(0,lambda:self.download_btn.configure(state="normal"))


# Starting the application. 

if __name__=="__main__":
    app =YouTubeDownloaderApp()
    app.mainloop()






    

    


    
