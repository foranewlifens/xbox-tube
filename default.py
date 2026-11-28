# Xbox Tube - first Kodi menu prototype
import sys
import urllib.parse

import xbmc
import xbmcgui
import xbmcplugin

HANDLE = int(sys.argv[1])
BASE_URL = sys.argv[0]


def add_menu_item(label, mode, description=""):
    url = BASE_URL + "?" + urllib.parse.urlencode({"mode": mode})
    item = xbmcgui.ListItem(label=label)
    if description:
        item.setInfo("video", {"plot": description})
    xbmcplugin.addDirectoryItem(
        handle=HANDLE,
        url=url,
        listitem=item,
        isFolder=True
    )


def show_home():
    xbmcplugin.setPluginCategory(HANDLE, "Xbox Tube")
    xbmcplugin.setContent(HANDLE, "videos")

    add_menu_item("Search", "search", "Search for videos")
    add_menu_item("Explore", "explore", "Discover videos")
    add_menu_item("Subscriptions", "subscriptions", "Your subscribed channels")
    add_menu_item("Library", "library", "Playlists and saved videos")

    xbmcplugin.endOfDirectory(HANDLE)


def show_placeholder(section):
    names = {
        "search": "Search",
        "explore": "Explore",
        "subscriptions": "Subscriptions",
        "library": "Library",
    }
    title = names.get(section, "Xbox Tube")
    xbmcgui.Dialog().notification(
        "Xbox Tube",
        title + " is not connected yet — we're building it!",
        xbmcgui.NOTIFICATION_INFO,
        3000
    )
    xbmcplugin.endOfDirectory(HANDLE)


params = dict(
    urllib.parse.parse_qsl(
        sys.argv[2][1:] if len(sys.argv) > 2 else ""
    )
)

mode = params.get("mode", "")

if mode:
    show_placeholder(mode)
else:
    show_home()
