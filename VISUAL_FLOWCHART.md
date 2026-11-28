# Visual Flowcharts

These diagrams use Mermaid. GitHub can render Mermaid diagrams in Markdown files.

## 1. Application startup and download flow

```mermaid
flowchart TD
    A([Start]) --> B[Import libraries]
    B --> C[Configure CustomTkinter theme]
    C --> D[Create YouTubeDownloaderApp object]
    D --> E[Run __init__]
    E --> F[Create window and widgets]
    F --> G[Start mainloop]
    G --> H[User enters video URL]
    H --> I[User selects destination folder]
    I --> J[User clicks Download]
    J --> K{URL and folder provided?}
    K -- No --> L[Display validation message]
    L --> G
    K -- Yes --> M[Disable download button]
    M --> N[Start worker thread]
    N --> O[Run yt-dlp download]
    O --> P[Progress hook receives updates]
    P --> Q[Schedule GUI progress update]
    Q --> R{Download completed?}
    R -- Yes --> S[Display success]
    R -- Error --> T[Display error]
    S --> U[Re-enable download button]
    T --> U
    U --> G
```

## 2. OOP structure

```mermaid
classDiagram
    class CTk {
        +window functionality
        +title()
        +geometry()
        +mainloop()
    }
    class YouTubeDownloaderApp {
        +save_path
        +url_entry
        +progress_bar
        +status_label
        +download_btn
        +__init__()
        +select_folder()
        +progress_hook(d)
        +start_download_thread()
        +download_video(url, save_path)
    }
    CTk <|-- YouTubeDownloaderApp
```

## 3. Threading concept

```mermaid
flowchart LR
    A[User clicks Download] --> B[Start worker thread]
    B --> C[Background: yt-dlp downloads]
    B --> D[Main thread: GUI event loop remains responsive]
    C --> E[Progress callback]
    E --> F[Schedule update using after]
    F --> D
    C --> G[Completion or error]
    G --> F
```

## 4. Class and object concept

```mermaid
flowchart TD
    A[Class: YouTubeDownloaderApp] --> B[Object: app1]
    A --> C[Object: app2]
    B --> D[app1.save_path = D:/Videos]
    C --> E[app2.save_path = D:/Python]
```

## Diagram note

The diagrams describe the intended application design. Update them if the implementation changes.
