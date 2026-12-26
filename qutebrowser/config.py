# qutebrowser config
# Docs: https://qutebrowser.org/doc/help/settings.html
# Greasemonkey scripts live in ./greasemonkey and are loaded from
# ~/.config/qutebrowser/greasemonkey. Reload them with :greasemonkey-reload.

# Keep this file as the source of truth. Settings changed with :set/:bind
# are not loaded from autoconfig.yml.
config.load_autoconfig(False)

# Search engines. Prefix a query with the key, e.g. :open yt lofi
c.url.searchengines = {
    "DEFAULT": "https://duckduckgo.com/?q={}",
    "d": "https://duckduckgo.com/?q={}",
    "g": "https://www.google.com/search?q={}",
    "yt": "https://www.youtube.com/results?search_query={}",
    "w": "https://en.wikipedia.org/w/index.php?search={}",
    "nl": "https://nl.wikipedia.org/w/index.php?search={}",
    "gh": "https://github.com/search?q={}",
    "r": "https://www.reddit.com/search/?q={}",
    "so": "https://stackoverflow.com/search?q={}",
    "aw": "https://wiki.archlinux.org/title/Special:Search?search={}",
    "arch": "https://archlinux.org/packages/?q={}",
    "aur": "https://aur.archlinux.org/packages?K={}",
    "mdn": "https://developer.mozilla.org/en-US/search?q={}",
    "pypi": "https://pypi.org/search/?q={}",
    "maps": "https://www.openstreetmap.org/search?query={}",
    "tl": "https://www.deepl.com/translator#nl/en/{}",
    "bol": "https://www.bol.com/nl/nl/s/?searchtext={}",
    "mp": "https://www.marktplaats.nl/q/{}/",
}
c.url.start_pages = ["https://start.duckduckgo.com"]
c.url.default_page = "https://start.duckduckgo.com"

# Force dark mode on websites
c.colors.webpage.bg = "#1e1e1e"
c.colors.webpage.preferred_color_scheme = "dark"
c.colors.webpage.darkmode.enabled = True
c.colors.webpage.darkmode.policy.images = "never"

# Dark UI to match Adwaita-dark
c.colors.tabs.bar.bg = "#1e1e1e"
c.colors.tabs.odd.bg = "#2a2a2a"
c.colors.tabs.even.bg = "#242424"
c.colors.tabs.odd.fg = "#d0d0d0"
c.colors.tabs.even.fg = "#d0d0d0"
c.colors.tabs.selected.odd.bg = "#3584e4"
c.colors.tabs.selected.even.bg = "#3584e4"
c.colors.tabs.selected.odd.fg = "#ffffff"
c.colors.tabs.selected.even.fg = "#ffffff"
c.colors.statusbar.normal.bg = "#1e1e1e"
c.colors.statusbar.normal.fg = "#eeeeee"
c.colors.statusbar.command.bg = "#1e1e1e"
c.colors.statusbar.insert.bg = "#1c711c"
c.colors.completion.odd.bg = "#242424"
c.colors.completion.even.bg = "#1e1e1e"
c.colors.completion.fg = "#eeeeee"
c.colors.completion.category.bg = "#2a2a2a"
c.colors.completion.category.fg = "#ffffff"
c.colors.completion.item.selected.bg = "#3584e4"
c.colors.completion.item.selected.fg = "#ffffff"
c.colors.hints.bg = "#f6d32d"
c.colors.hints.fg = "#1e1e1e"

c.completion.shrink = True
c.scrolling.smooth = True
c.tabs.last_close = "startpage"
c.tabs.show = "multiple"
c.tabs.title.format = "{audio}{current_title}"
c.auto_save.session = True

# Ad blocking. Brave-style lists need the python-adblock package;
# "auto" falls back to host blocking until that package is installed.
c.content.blocking.enabled = True
c.content.blocking.method = "auto"
c.content.blocking.adblock.lists = [
    "https://easylist.to/easylist/easylist.txt",
    "https://easylist.to/easylist/easyprivacy.txt",
    "https://easylist-downloads.adblockplus.org/easylistdutch.txt",
]

c.content.autoplay = False
c.content.webrtc_ip_handling_policy = "default-public-interface-only"
c.content.geolocation = False
c.content.canvas_reading = False

c.downloads.location.directory = "~/Downloads"
c.editor.command = ["xterm", "-e", "nvim", "{file}", "-c", "normal {line}G{column0}l"]

config.bind("xd", "config-cycle colors.webpage.darkmode.enabled")
config.bind("xb", "config-cycle content.blocking.enabled")
config.bind("gr", "greasemonkey-reload")
config.bind(",m", "spawn --userscript view_in_mpv")
