# Step-by-Step Guide: Build, Run and Publish

This guide assumes Windows 10/11 and Command Prompt. Replace example paths and repository names with your own.

## Part A — Prepare the local project

1. Create a folder named `YouTube-Video-Downloader`.
2. Put your corrected Python application in `app.py`.
3. Copy the documentation files from this starter pack into the project folder.
4. Create the folders `docs/images`, `docs/diagrams` and `tests`.
5. Review `requirements.txt` and `.gitignore`.

**Important:** Do not upload the original pasted code unchanged. First fix the class indentation, widget names (`CTkLabel`, `CTkButton`, `CTkProgressBar`), misspelled attributes, progress percentage formatting and progress-hook branch indentation. Test the corrected app locally.

## Part B — Create and test a virtual environment

Open Command Prompt in the project folder:

```bat
python --version
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

If Windows says `python` is not recognized, install Python and enable the option to add Python to PATH, then reopen Command Prompt.

## Part C — Install Git

1. Download Git for Windows from https://git-scm.com/download/win.
2. Install using the standard options unless your organization requires different settings.
3. Open a new Command Prompt.
4. Verify:

```bat
git --version
```

## Part D — Configure Git identity

Use the name and email you want associated with your commits:

```bat
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Use an email address associated with your GitHub account, or a GitHub-provided private noreply address if you prefer not to expose your personal email.

## Part E — Initialize the local repository

In Command Prompt, change to your project folder:

```bat
cd /d D:\Your\Path\YouTube-Video-Downloader
git init
git status
```

Check that `.gitignore` is present. Git should not track `.venv`, downloaded media or secrets.

Stage and commit:

```bat
git add .
git status
git commit -m "Initial commit: YouTube downloader project structure"
```

Review `git status` before committing. Do not commit cookies, browser profiles, authentication files, API keys or private information.

## Part F — Create a GitHub repository

1. Sign in at https://github.com.
2. Select **New repository**.
3. Repository name: `youtube-video-downloader`.
4. Add a short description.
5. Choose **Private** initially while the project is being developed. You can change visibility later.
6. When pushing an existing local project, do not initialize the GitHub repository with a README, license or `.gitignore`; those files already exist locally.
7. Create the repository.

## Part G — Connect local Git to GitHub

Copy the HTTPS repository URL from GitHub. It will look like:

`https://github.com/YOUR-USERNAME/youtube-video-downloader.git`

Then run:

```bat
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/youtube-video-downloader.git
git remote -v
git push -u origin main
```

Authenticate using GitHub's supported sign-in flow or credential manager. Do not put a password or personal access token directly in a command or source file.

## Part H — Verify the upload

1. Refresh the GitHub repository page.
2. Confirm that `README.md`, `app.py`, `requirements.txt`, documentation and `.gitignore` appear.
3. Open `README.md` and check the rendered content.
4. Confirm that `.venv`, downloaded videos and secrets are absent.

## Part I — Make future changes

After editing code or documentation:

```bat
git status
git add .
git commit -m "Describe the change"
git push
```

Useful commands:

```bat
git log --oneline
git diff
git status
git remote -v
```

## Common problems

### `git` is not recognized

Install Git for Windows, close and reopen Command Prompt, then run `git --version`.

### `remote origin already exists`

Check the current remote:

```bat
git remote -v
```

If it points to the wrong repository, update it:

```bat
git remote set-url origin https://github.com/YOUR-USERNAME/youtube-video-downloader.git
```

### Push is rejected because the remote contains a README

This usually happens when GitHub was initialized with files. For a beginner, the safest route is to create a new empty repository or carefully reconcile the histories before pushing. Do not blindly force-push.

### A large video file is being committed

Remove it from Git tracking, add an appropriate ignore rule, and commit the removal:

```bat
git rm --cached path\to\video.mp4
```

### A secret was committed

Removing it in a later commit does not erase it from Git history. Revoke or rotate the exposed credential immediately, then follow GitHub's guidance for sensitive-data removal.
