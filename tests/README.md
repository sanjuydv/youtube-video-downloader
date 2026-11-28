# Tests

Automated tests will be added here as the application is refactored.

Suggested initial test cases:

1. Empty URL is rejected.
2. Missing destination folder is rejected.
3. A selected folder is stored on the application object.
4. Progress calculation handles known total bytes.
5. Download success restores the Download button.
6. Download failure restores the Download button.

For reliable automated tests, separate input validation and download configuration from GUI widget code.
