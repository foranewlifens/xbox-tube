# Xbox Tube - Kodi menu prototype
import sys
import urllib.parse

import xbmcgui
import xbmcplugin

HANDLE = int(sys.argv[1])
BASE_URL = sys.argv[0]

SECTIONS = {
    "explore": "Explore",
    "subscriptions": "Subscriptions",
    "library": "Library",
}


def add_item(label, mode, description=""):
    url = BASE_URL + "?" + urllib.parse.urlencode({"mode": mode})
    item = xbmcgui.ListItem(label=label)
    if description:
        item.setInfo("video", {"plot": description})

    xbmcplugin.addDirectoryItem(
        handle=HANDLE,
        url=url,
        listitem=item,
        isFolder=True,
    )


def show_home():
    xbmcplugin.setPluginCategory(HANDLE, "Xbox Tube")
    xbmcplugin.setContent(HANDLE, "videos")

    add_item("Search videos", "search", "Find a video")
    add_item("Explore", "explore", "Discover videos")
    add_item("Subscriptions", "subscriptions", "Your subscribed channels")
    add_item("Library", "library", "Playlists and saved videos")

    xbmcplugin.endOfDirectory(HANDLE)


def show_search():
    query = xbmcgui.Dialog().input("Search Xbox Tube")
    if query:
        xbmcgui.Dialog().notification(
            "Xbox Tube",
            "Search entered: " + query,
            xbmcgui.NOTIFICATION_INFO,
            3000,
        )
    xbmcplugin.endOfDirectory(HANDLE)


def show_placeholder(mode):
    title = SECTIONS.get(mode, "Xbox Tube")
    xbmcgui.Dialog().notification(
        "Xbox Tube",
        title + " is not connected yet.",
        xbmcgui.NOTIFICATION_INFO,
        3000,
    )
    xbmcplugin.endOfDirectory(HANDLE)


params = dict(
    urllib.parse.parse_qsl(
        sys.argv[2][1:] if len(sys.argv) > 2 else ""
    )
)

mode = params.get("mode", "")

if mode == "search":
    show_search()
elif mode:
    show_placeholder(mode)
else:
    show_home()
