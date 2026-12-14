# Members Area with Flask

**Student:** Your Name Here
**Course:** CIT 313 Web Programming II, Spring 2027

## How to run

Work in VS Code on your own computer. If you haven't yet, do the one-time **Week 1 Computer Setup** in Blackboard (VS Code, Python, Git). Then in VS Code use **File > Open Folder** and open this repo's folder (the one you cloned from GitHub).

1. The first time only: **Terminal > Run Task... > Install Flask** (or `py -m pip install -r requirements.txt` on Windows, `python3 -m pip install -r requirements.txt` on a Mac).
2. Menu **Terminal > Run Task... > Run Flask** (or `py -m flask --app app run --debug --port 3000` on Windows, `python3 -m flask --app app run --debug --port 3000` on a Mac). Leave that terminal open.
3. Open http://localhost:3000 in your browser. Refresh it to see your edits. Press Ctrl+C in the terminal to stop the server.
4. Log in with CIT313 / student.
5. To look at the data: `py -m flask --app app sql "SELECT * FROM member"` (Mac: `python3 -m flask ...`) in a second terminal.
6. To start the database over: stop Flask (Ctrl+C), then **Terminal > Run Task... > Reset Database**.

## Questions

1. Open View Source and dev tools after logging in. Where can you see the password now? Where is the members content before you log in?
2. Why does the /login route give the same message for a wrong username and a wrong password?
3. Why do we store a password hash instead of the password, and why use a prepared statement (the `?` placeholder)?

## Screenshots

(Error message; members content; the AJAX request to /login and its JSON response in the Network tab.)

## Sources

(List any websites, videos or AI tools you used and what you used them for.)

## Submitting

In the Source Control panel, write a commit message, **Commit**, then **Sync Changes** (or `git add .`, `git commit -m "message"`, `git push`). Your last push before the deadline is what gets graded.
