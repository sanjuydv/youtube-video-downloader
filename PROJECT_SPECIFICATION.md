# Project Specification: YouTube Video Downloader

## 1. Purpose

Create a desktop GUI application that provides a simple interface for downloading online videos when the user has the necessary rights and permissions.

## 2. Intended users

- Python learners practising GUI development
- Users who need a desktop interface for authorized media downloads

## 3. Scope

### In scope

1. Accept a video URL from the user.
2. Let the user select an output folder.
3. Validate that a URL and output folder have been provided.
4. Start the download without freezing the GUI.
5. Display download progress where the extractor provides usable progress data.
6. Display success or failure feedback.
7. Re-enable the download control when the task finishes.

### Out of scope for the first version

- Playlist downloads
- Batch URL downloads
- User accounts or authentication management
- Cloud storage
- Automatic updates
- Downloading content without authorization

## 4. Functional requirements

| ID | Requirement | Expected result |
|---|---|---|
| FR-01 | Enter video URL | URL field accepts text |
| FR-02 | Select folder | Folder picker returns a path |
| FR-03 | Validate inputs | Missing URL or folder prevents starting |
| FR-04 | Start download | Download task runs in a worker thread |
| FR-05 | Show progress | Progress bar and status are updated safely |
| FR-06 | Show completion | Success message appears after completion |
| FR-07 | Handle errors | A readable error message appears |
| FR-08 | Restore controls | Download button is enabled after completion or failure |

## 5. Non-functional requirements

- Keep the interface responsive during network operations.
- Keep GUI widget updates on the GUI/main thread.
- Show clear messages to a beginner user.
- Keep dependencies documented.
- Do not commit downloaded media, credentials, cookies or private data to Git.

## 6. Technical design

- `YutTubeDownloaderApp` (recommended spelling: `YouTubeDownloaderApp`) is the main application class.
- The class inherits from `customtkinter.CTk`.
- `__init__()` initializes the window, state and widgets.
- `select_folder()` handles destination-folder selection.
- `start_download_thread()` validates inputs and starts the worker thread.
- `download_video()` configures and runs yt-dlp.
- `progress_hook()` receives progress events from yt-dlp.
- GUI updates from the worker should be marshalled to the GUI thread, for example using `after()` or a thread-safe queue.

## 7. Acceptance criteria

- Application opens without Python exceptions.
- URL and destination folder are required.
- Empty inputs produce a clear message.
- Starting a download does not freeze the interface.
- Progress is displayed when yt-dlp provides progress information.
- Completion and error states are displayed.
- The download button is restored after success or failure.

## 8. Risks and constraints

- Website extraction behavior can change; keep yt-dlp updated.
- Some extraction cases may require a supported JavaScript runtime.
- Some formats may require FFmpeg for merging.
- Network, permissions, age restrictions, private content and geographic restrictions may prevent a download.
- Use only content that you are legally and contractually permitted to download.
