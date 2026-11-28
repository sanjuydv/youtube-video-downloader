# YouTube Video Downloader

A beginner-friendly desktop application built with Python, CustomTkinter and yt-dlp. The application is designed to let a user enter a video URL, choose a destination folder, start a download, and view progress.

> **Important:** Download only content that you own or are authorized to download. Follow the applicable platform terms, copyright laws and content-owner permissions.

## Project status

**Learning project / under development.** The source code shared during the learning discussion needs corrections and testing before it should be treated as a working release. In particular, check class-method indentation, CustomTkinter widget names, variable spelling, progress-hook indentation and GUI-thread updates.

## Planned features

- Dark-themed desktop interface
- Video URL input
- Destination-folder selection
- Download progress display
- Success and error messages
- Background download thread to keep the interface responsive

## Technology stack

- Python 3.10 or later (recommended)
- CustomTkinter – desktop interface
- yt-dlp – media extraction and download engine
- threading – background work
- tkinter.filedialog – folder selection

## Project structure

```text
YouTube-Video-Downloader/
├── app.py
├── requirements.txt
├── README.md
├── PROJECT_SPECIFICATION.md
├── STEP_BY_STEP_GUIDE.md
├── LEARNING_GUIDE.md
├── VISUAL_FLOWCHART.md
├── .gitignore
├── docs/
│   ├── images/
│   └── diagrams/
└── tests/
```

## Setup on Windows

1. Install Python 3.10 or later.
2. Open Command Prompt in the project folder.
3. Create a virtual environment:

   ```bat
   python -m venv .venv
   ```

4. Activate it:

   ```bat
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```bat
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Place your corrected application code in `app.py`.
7. Run:

   ```bat
   python app.py
   ```

### External runtime notes

Some YouTube extraction scenarios may require a JavaScript runtime such as Deno, depending on the yt-dlp version and the website's current challenge requirements. Install and configure it only when yt-dlp reports that it is needed. FFmpeg may also be needed for formats that require merging separate audio and video streams.

## Learning path

Start with `LEARNING_GUIDE.md`, then read `VISUAL_FLOWCHART.md`. Use `STEP_BY_STEP_GUIDE.md` while setting up and running the application. The specification is in `PROJECT_SPECIFICATION.md`.

## Git and GitHub

Follow `STEP_BY_STEP_GUIDE.md` to initialize Git, make your first commit, create a GitHub repository, connect the remote repository and push your project.

## Screenshots

Add your own application screenshot to `docs/images/` after the application runs successfully. Do not add screenshots containing personal information, tokens or private paths.

## License

No license has been selected yet. If you intend to make the repository public or allow reuse, choose an appropriate license after considering your ownership and the licenses of dependencies. Do not assume that a public GitHub repository automatically grants reuse rights.
