#!/bin/zsh

choices="open file: PDF
open folder: Downloads
system settings: Switch input source
system settings: Use MacBook microphone
yabai: Toggle service
yabai: Toggle window float
yabai: Set layout to BSP
yabai: Set layout to stack
sketchybar: Toggle visibility
open website: GitHub
open website: Google
open website: Gmail
open website: Google Calendar
open website: Hacker News
open website: Google News
open app: Ghostty
open app: Zen"

selection=$(echo "$choices" | choose)

case "$selection" in
    "open file: PDF")
        exec "${0:A:h}/readpdf.sh" ;;
    "open folder: Downloads")
        open -a Finder "$HOME/Downloads" ;;
    "system settings: Switch input source")
        osascript -e 'tell application "System Events" to key code 49 using {control down, option down}' ;;
    "system settings: Use MacBook microphone")
        exec /opt/homebrew/bin/SwitchAudioSource -t input -s 'MacBook Air Microphone' ;;
    "yabai: Toggle service")
        exec /bin/zsh "${0:A:h}/../toggleyabai.sh" ;;
    "yabai: Toggle window float")
        exec /opt/homebrew/bin/yabai -m window --toggle float ;;
    "yabai: Set layout to BSP")
        exec /opt/homebrew/bin/yabai -m space --layout bsp ;;
    "yabai: Set layout to stack")
        exec /opt/homebrew/bin/yabai -m space --layout stack ;;
    "sketchybar: Toggle visibility")
        exec /opt/homebrew/bin/sketchybar --bar hidden=toggle ;;
    "open website: GitHub")
        open https://github.com ;;
    "open website: Google")
        open https://google.com ;;
    "open website: Gmail")
        open https://gmail.com ;;
    "open website: Google Calendar")
        open https://calendar.google.com ;;
    "open website: Hacker News")
        open https://news.ycombinator.com ;;
    "open website: Google News")
        open https://news.google.com ;;
    "open app: Ghostty")
        open /Applications/Ghostty.app/ ;;
    "open app: Zen")
        open /Applications/Zen.app/ ;;
esac
