# Solution

The vulnerability lies in the fact that the files used to hold the username, password and the flag is on the client's side. By inspecting the website, the `login()` function is parsed into the Login button, called on each click. If you look at the JavaScript, you'll realise that it fetches `user.txt` and `password.txt` for user/password comparisons. You can retrieve these file contents either by executing `fetch("user.txt")` yourself in the browser console, or by appending `/user.txt` to the URL. A more elegant way of solving this challene is simply running `fetch("favicon")`, as the flag is stored in this file, and the file name is designed to misguide attackers. 

