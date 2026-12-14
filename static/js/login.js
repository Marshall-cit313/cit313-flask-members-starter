// Members Area with Flask - CIT 313 Flask Homework
// The browser no longer knows the password. It sends what the user typed to the Flask route /login
// with AJAX, and Flask answers with JSON:
//   success: { "success": true,  "html": "<section>...members content...</section>" }
//   failure: { "success": false, "message": "Incorrect username or password." }

$(function () {
  // TODO 1: on submit, prevent the reload. If a field is empty, show the error here (no request needed).

  // TODO 2: send the username and password with $.ajax: url "login", method "POST", dataType "json".

  // TODO 3: on success === false, show response.message in #login-error and clear the password.
  //         On success === true, fade the form out, THEN put response.html into #content and fade it in.

  // TODO 4: if the request itself fails (.fail), show "The server could not be reached."

  // TODO 5: the sections and Log out button arrive AFTER the page loads, so use delegated events:
  //         $("#content").on("click", ".section-toggle", function () { ... });
});
