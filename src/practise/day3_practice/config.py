import urllib.parse


DEMO_HTML = """
<html><body>
  <input id="username">
  <input id="password">
  <button id="login" onclick="setTimeout(function(){document.getElementById('msg').innerText='welcome';}, 1500)">Go</button>
  <div id="msg"></div>
</body></html>
"""
BASE_URL = 'data:text/html;charset=utf-8,' + urllib.parse.quote(DEMO_HTML)
BROWSER = 'firefox'
TIMEOUT = 10

