"""
Redirect tracer: follow HTTP redirects hop-by-hop using HEAD requests only.

The destination page's body is never downloaded -- each hop only asks the
server "what and where is this", via HEAD. Used by the URL Safety Checker's
optional "follow redirects" feature so it can show where a shortened/suspicious
link actually ends up without ever opening it.
"""
import urllib.error
import urllib.parse
import urllib.request

from core.common import USER_AGENT

MAX_HOPS = 10
TIMEOUT = 6

_REDIRECT_CODES = (301, 302, 303, 307, 308)


class _NoAutoRedirect(urllib.request.HTTPErrorProcessor):
    """Hand every response back as-is instead of silently following it,
    so each hop can be inspected and recorded individually."""

    def http_response(self, request, response):
        return response

    https_response = http_response


def trace(start_url):
    """
    Follow redirects one hop at a time.

    Returns (hops, problem):
      hops    -- ordered list of {"url": str, "status": int|None} dicts,
                 starting with `start_url` itself.
      problem -- an error string, or None if the chain was followed cleanly
                 (ending either on a non-redirect status or MAX_HOPS).
    """
    opener = urllib.request.build_opener(_NoAutoRedirect)
    hops = []
    seen = set()
    url = start_url

    for _ in range(MAX_HOPS):
        if url in seen:
            return hops, "Redirect loop detected."
        seen.add(url)

        request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
        try:
            with opener.open(request, timeout=TIMEOUT) as response:
                status = response.status
                location = response.headers.get("Location")
        except urllib.error.HTTPError as error:
            # Some servers reject HEAD outright (405); treat as end of the chain.
            hops.append({"url": url, "status": error.code})
            return hops, None
        except (urllib.error.URLError, OSError, ValueError) as error:
            hops.append({"url": url, "status": None})
            return hops, f"Could not reach {url}: {error}"

        hops.append({"url": url, "status": status})

        if status in _REDIRECT_CODES and location:
            url = urllib.parse.urljoin(url, location)
            continue
        return hops, None

    return hops, f"Stopped after {MAX_HOPS} redirects (possible loop)."
