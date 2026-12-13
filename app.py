
# ==========================================================
# STREAMLIT IMPLEMENTATION
# ==========================================================

import os
import yt_dlp
import streamlit as st


from modules.transcript_extractor import extract_transcript
from modules.ai_summarizer import generate_summary
from modules.pdf_generator import generate_pdf

import sys
import shutil
import logging
import traceback
import subprocess
from pathlib import Path

def setup_deno():

    deno_bin = Path.home() / ".deno" / "bin"
    deno_exe = deno_bin / "deno"

    if not deno_exe.is_file():

        script_path = (
            Path(__file__).resolve().parent
            / "install_deno.sh"
        )

        result = subprocess.run(
            ["sh", str(script_path)],
            capture_output=True,
            text=True,
            timeout=180,
            check=False
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"Deno installation failed: {result.stderr}"
            )

    if not deno_exe.is_file():
        raise RuntimeError("Deno executable not found")

    os.environ["PATH"] = (
        str(deno_bin)
        + os.pathsep
        + os.environ.get("PATH", "")
    )

    return str(deno_exe)

@st.cache_resource
def initialize_deno():
    return setup_deno()

try:
    deno_path = initialize_deno()
    print(f"Deno initialized: {deno_path}", flush=True)

except Exception as e:
    deno_path = None
    st.warning(f"Deno setup failed: {e}")

ffmpeg_path = shutil.which("ffmpeg")

if ffmpeg_path:
    st.success(f"FFmpeg found: {ffmpeg_path}")
else:
    st.error("FFmpeg is not installed")


class YTDLPLogger:

    def debug(self, msg):
        print(f"[YT-DLP DEBUG] {msg}", flush=True)

    def warning(self, msg):
        print(f"[YT-DLP WARNING] {msg}", flush=True)

    def error(self, msg):
        print(f"[YT-DLP ERROR] {msg}", flush=True)


    


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="YouTube AI Notes Generator",
    page_icon="🎥",
    layout="centered"
)

st.title("🎥 YouTube AI Notes Generator")
st.markdown(
    "Generate transcripts, AI summaries, PDFs and download YouTube videos."
)

# ==========================================================
# INPUT URL
# ==========================================================

youtube_url = st.text_input(
    "YouTube URL",
    placeholder="Paste YouTube URL here..."
)

# ==========================================================
# DOWNLOAD VIDEO SECTION
# ==========================================================

st.subheader("📥 Download Video")

# download_folder = st.text_input(
#     "Enter download folder path",
#     value="downloads"
# )

download_folder = "downloads"

os.makedirs(download_folder, exist_ok=True)

if st.button("Download Video"):

    if not youtube_url:
        st.error("Please enter a YouTube URL")

    else:

        try:

            os.makedirs(download_folder, exist_ok=True)

            # progress_bar = st.progress(0)
            progress_bar = st.progress(0, text="Downloading Video: 0%")

            def progress_hook(d):

                if d["status"] == "downloading":

                    total = (
                        d.get("total_bytes")
                        or d.get("total_bytes_estimate")
                    )

                    downloaded = d.get(
                        "downloaded_bytes",
                        0
                    )

                    if total:

                        percent = int(
                            downloaded * 100 / total
                        )

                        # progress_bar.progress(percent)
                        percent = max(0, min(percent, 100))

                        progress_bar.progress(
                            percent,
                            text=f"Downloading Video: {percent}%"
                        )


            # ydl_opts = {
            #         'format': 'bv*[ext=mp4]+ba[ext=m4a]/bv*+ba/b',
            #         'merge_output_format': 'mp4',
            #         "outtmpl": os.path.join(
            #             download_folder,
            #             "%(title)s.%(ext)s"
            #         ),
            #         "noplaylist": True,
            #         "progress_hooks": [progress_hook]
            #     }

            ydl_opts = {                    
                    "format": "bv[ext=mp4]+ba[ext=m4a]/bv+ba/b",
                    # "format": "136+140",
                    "merge_output_format": "mp4",
                    "outtmpl": os.path.join(
                        download_folder,
                        "%(title)s.%(ext)s"
                    ),
                    "noplaylist": True,
                    "progress_hooks": [progress_hook],
                    "logger": YTDLPLogger(),
                    "verbose": True,
                    "retries": 3,
                    "fragment_retries": 3,
                    "socket_timeout": 30,
                    "remote_components": ["ejs:github"],
                }

            if deno_path:
                ydl_opts["js_runtimes"] = {
                "deno": {"path": deno_path}
    }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([youtube_url])

            # progress_bar.progress(100)
            progress_bar.progress(
                100,
                text="Download Completed: 100%"
            )

            st.success(
                "Video downloaded successfully."
            )

        except Exception as e:
            st.error(
                f"Download failed: {str(e)}"
            )

            print("DOWNLOAD ERROR DETAILS:", 
                  str(e), 
                  flush=True
                  )
            

# ==========================================================
# GENERATE NOTES SECTION
# ==========================================================

st.subheader("📝 Generate Notes PDF")

pdf_output_folder = st.text_input(
    "PDF Output Folder",
    value="summaries"
)

if st.button("Generate Notes PDF"):

    if not youtube_url:

        st.error(
            "Please enter a YouTube URL."
        )

    else:

        try:

            os.makedirs(
                pdf_output_folder,
                exist_ok=True
            )

            status = st.empty()

            # -----------------------------------------
            # Transcript
            # -----------------------------------------

            status.info(
                "Extracting Transcript..."
            )

            video_data = extract_transcript(
                youtube_url
            )

            # -----------------------------------------
            # Summary
            # -----------------------------------------

            status.info(
                "Generating AI Summary..."
            )

            summary_data = generate_summary(
                transcript=video_data["transcript"],
                video_title=video_data["title"]
            )

            # -----------------------------------------
            # PDF
            # -----------------------------------------

            status.info(
                "Generating PDF..."
            )

            pdf_path = generate_pdf(
                summary_data,
                output_folder=pdf_output_folder
            )

            status.success(
                "PDF Generated Successfully"
            )

            st.success(
                f"PDF saved at: {pdf_path}"
            )

            if os.path.exists(pdf_path):

                with open(pdf_path, "rb") as file:

                    st.download_button(
                        label="📄 Download PDF",
                        data=file,
                        file_name=os.path.basename(
                            pdf_path
                        ),
                        mime="application/pdf"
                    )

            # Optional display

            with st.expander(
                "View Transcript"
            ):
                st.write(
                    video_data.get(
                        "transcript",
                        ""
                    )
                )

            with st.expander(
                "View Summary"
            ):
                st.write(summary_data)

        except Exception as e:

            import traceback

            traceback.print_exc()

            st.error(
                f"Error: {str(e)}"
            )

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")
st.caption(
    "YouTube AI Learning Notes Generator"
)