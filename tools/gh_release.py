"""Print the latest release tag and asset download URLs for GitHub repos given as owner/name."""
import re
import sys
import urllib.request


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


opener = urllib.request.build_opener(NoRedirect)
for repo in sys.argv[1:]:
    try:
        opener.open(f"https://github.com/{repo}/releases/latest")
        print(repo, "no redirect")
        continue
    except urllib.error.HTTPError as e:
        tag = e.headers["Location"].rsplit("/tag/", 1)[1]
    html = urllib.request.urlopen(f"https://github.com/{repo}/releases/expanded_assets/{tag}").read().decode()
    print("==", repo, tag)
    for url in sorted(set(re.findall(r'/[^"]+/releases/download/[^"]+', html))):
        print("  https://github.com" + url)
