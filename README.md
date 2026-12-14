# Members Area with Flask

**Student:** Your Name Here
**Course:** CIT 313 Web Programming II, Spring 2027

## How to run

Open your repo on GitHub, then **Code > Codespaces > Create codespace on main**. It opens VS Code in your browser with everything installed. Flask is installed for you the first time. Then **Terminal > Run Task... > Run Flask**; the page opens in a new tab (or click the globe icon on port 3000 in the **Ports** tab). Log in with CIT313 / student.

To see the member table: `python3 -m flask --app app sql "SELECT * FROM member"`. To start the database over: stop Flask, then **Terminal > Run Task... > Reset Database**.

On your own computer (optional): `pip install -r requirements.txt`, then `flask --app app run --debug --port 3000` and open http://127.0.0.1:3000.

## Questions

1. Open View Source and dev tools after logging in. Where can you see the password now? Where is the members content before you log in?
2. Why does the /login route give the same message for a wrong username and a wrong password?
3. Why do we store a password hash instead of the password, and why use a prepared statement (the `?` placeholder)?

## Screenshots

(Error message; members content; the AJAX request to /login and its JSON response in the Network tab.)

## Sources

(List any websites, videos or AI tools you used and what you used them for.)
