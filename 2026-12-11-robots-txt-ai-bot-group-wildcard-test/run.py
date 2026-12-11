import subprocess, sys, urllib.robotparser, pathlib, platform
GBIN = sys.argv[1]
tests = [
 ("A","GPTBot","https://example.com/private/a.html"),
 ("A","GPTBot","https://example.com/drafts/a.html"),
 ("A","ExampleBot","https://example.com/private/a.html"),
 ("B","ClaudeBot","https://example.com/private/a.html"),
 ("B","ClaudeBot","https://example.com/drafts/a.html"),
 ("C","GPTBot","https://example.com/drafts/a.html"),
 ("C","GPTBot","https://example.com/members/a.html"),
 ("D","GPTBot","https://example.com/drafts/a.html"),
 ("E","ExampleBot","https://example.com/docs/public/a.html"),
 ("E","ExampleBot","https://example.com/docs/a.html"),
 ("F","ExampleBot","https://example.com/files/a.pdf"),
 ("F","ExampleBot","https://example.com/files/a.pdf?v=2"),
 ("G","ClaudeBot","https://example.com/index.html"),
 ("G","ClaudeBot","https://example.com/private/a.html"),
]
print("python", platform.python_version())
print("case|ua|path|python_urllib|google_robotstxt")
for c, ua, url in tests:
 f = pathlib.Path(__file__).parent/"cases"/f"{c}.txt"
 rp = urllib.robotparser.RobotFileParser()
 rp.parse(f.read_text().splitlines())
 py = "allow" if rp.can_fetch(ua, url) else "disallow"
 out = subprocess.run([GBIN, str(f), ua, url], capture_output=True, text=True).stdout
 g = "disallow" if "DISALLOWED" in out else ("allow" if "ALLOWED" in out else "?:"+out.strip())
 path = url.split("example.com",1)[1]
 print(f"{c}|{ua}|{path}|{py}|{g}")
