# Learning Guide: Python Concepts Used in This Project

This guide connects the YouTube Downloader code to beginner Python concepts.

## 1. Imports

```python
import threading
import customtkinter as ctk
import yt_dlp
from tkinter import filedialog
```

- `threading`: runs a task in a separate thread.
- `customtkinter`: provides GUI widgets.
- `yt_dlp`: performs media extraction and download work.
- `filedialog`: opens the operating system's folder picker.

## 2. Class and object

```python
class YouTubeDownloaderApp(ctk.CTk):
    pass

app = YouTubeDownloaderApp()
```

A class is a blueprint. An object is an instance created from that blueprint. The application class inherits window functionality from `ctk.CTk`.

## 3. Constructor: `__init__`

```python
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Asha")
```

`__init__()` initializes a newly created object. In the example, `self.name` stores data on that particular object.

## 4. What is `self`?

`self` refers to the current object. When you call `app.select_folder("D:/Videos")`, Python passes `app` as the first argument to the instance method.

## 5. Instance attributes

Examples from the application:

- `self.save_path`
- `self.url_entry`
- `self.progress_bar`
- `self.status_label`
- `self.download_btn`

These belong to an individual application object.

## 6. Methods

Methods are functions defined inside a class:

- `select_folder()`
- `progress_hook()`
- `start_download_thread()`
- `download_video()`

## 7. Inheritance and `super()`

```python
class YouTubeDownloaderApp(ctk.CTk):
    def __init__(self):
        super().__init__()
```

The application class inherits from CustomTkinter's window class. `super().__init__()` initializes the parent class.

## 8. Dictionaries

```python
ydl_opts = {
    "format": "best",
    "progress_hooks": [self.progress_hook]
}
```

A dictionary stores key-value pairs. Here, yt-dlp reads the settings from this dictionary.

## 9. Conditions and validation

```python
if not url:
    return
```

This checks whether the URL is empty. `return` exits the current function.

## 10. Threading

A network download can take time. Running it in a worker thread helps keep the GUI responsive.

```python
thread = threading.Thread(
    target=self.download_video,
    args=(url, self.save_path),
    daemon=True
)
thread.start()
```

`target` is the function to run. `args` supplies its arguments. `start()` starts the worker.

## 11. Progress hooks and callbacks

yt-dlp calls the registered progress hook with a dictionary describing the download state. The application reads values such as status, total bytes and downloaded bytes.

## 12. GUI thread safety

Tkinter widgets should be updated on the GUI thread. A worker thread should schedule GUI updates using `after()` or communicate through a thread-safe queue. Avoid directly changing widgets from the download worker.

## 13. Exceptions

```python
try:
    # perform operation
except Exception as error:
    # report failure
finally:
    # restore controls / cleanup
```

`try` runs the operation, `except` handles an error, and `finally` runs after the try/except processing.

## Practice exercises

1. Add a `video_url` instance attribute.
2. Create a method named `set_video_url()`.
3. Create a method named `show_details()` that displays the URL and selected folder.
4. Create two objects and give each a different destination folder.
5. Explain why `self` is passed automatically when calling an instance method.
