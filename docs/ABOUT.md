[Home](../README.md) · [PDF guide](StillCue_Guide_en.pdf) · [Install](StillCue_Install_en.pdf) · [Features](FEATURES.md) · [Videos](VIDEOS.md) · [Themes](THEMES.md) · [Settings](SETTINGS.md) · [Reference](REFERENCE.md) · **About** · [Privacy](PRIVACY.md) · [العربية](ABOUT.ar.md)

# About StillCue
StillCue is a program for Windows 10 and 11. It puts a small island at the top of the screen, like the one on an iPhone, and a dock at the bottom in place of the taskbar. The island shows what is happening now; rest the pointer on it and it opens into 29 tabs of everyday tools, in four groups: Home, My day, Tools and PC.

It is for people who jump between many small programs all day: a clipboard manager, a screen recorder, a file converter, a to-do list, a volume mixer. Here they are one program with one look, in Arabic and English.

## In numbers
| | |
|---|---|
| Features | 63, in 29 tabs (four groups), the closed island and the dock |
| Themes | 136 ready, plus your own colours or your wallpaper's |
| Settings | 36 pages, with a search box; every tab and extra can be turned off |
| Languages | Arabic and English, chosen separately for the island and the settings |
| Shortcuts | 10, all of which can be changed |
| Installer | 92 MB, and about 330 MB once installed |
| Memory | about 40 MB at rest, about 150 MB while open, and about 170 MB more while a moving wallpaper plays |
| Processor | under 1 % at rest, a moving wallpaper included |
| Opening | 0.24 s |

The last three were measured on one laptop with Windows 11. Yours will differ.

## What it needs
- Windows 10 (2004 or newer) or Windows 11, 64-bit. There is no Mac version, and no app for the phone.
- No administrator rights, and no account.
- The internet only for things like the weather, matches and updates. The rest works without it.
- For voice typing, meetings and captions: one download of about 200 MB, only when you ask for it.
- For quick AI questions and meeting summaries: your own key from Claude, Gemini, OpenAI or a compatible service.

## What it may read
The first window asks for five permissions, and all of them can stay off: notifications, the clipboard, the microphone for recordings, file names for search, and the names of the sites you visit for screen time. They can be changed at any time in Settings, Permissions. [What leaves the PC](PRIVACY.md) lists every online service.

## How the parts fit
```mermaid
flowchart LR
  Win["Windows: music, sound, files, notifications, battery"] --> S["StillCue"]
  Net["Weather, wallpapers, updates (only when used)"] --> S
  S --> I["Island and its 29 tabs"]
  S --> D["Dock"]
  S --> K["Desktop cards"]
  S <--> F["Your data, on this PC"]
```
Your data is kept in `%LOCALAPPDATA%\StillCue\data`. If StillCue ever stops by itself, it opens again and Windows' taskbar comes back meanwhile. Parts by others are listed in [NOTICES](../NOTICES.txt).

## What this repository is
The place to download StillCue and to read about it. The program's source code is private and is not here. GitHub adds two files named "Source code" to every release by itself: they hold only these pages.

## How it is tested
Every version is tried on a real Windows PC before it is published: each page is opened and used, files are converted, and an installation over the version before must keep everything that was saved. Each release has a `SHA256SUMS.txt`, and the program checks a new version against it before installing.

## What it does not do, and what is not tried yet
- The installer is not signed, so Windows shows a blue warning the first time.
- The meeting summary and quick AI answers need your own key.
- Outlook and Apple calendars can be read, not changed.
- It has not been tried yet on Windows 10, on two screens at once, or with a real Google account. If you try one of these, [tell us how it went](https://github.com/pikachu8240/StillCue/issues/new/choose).

## What comes next
A signed installer or a Microsoft Store version, so that the warning goes away. For what has changed so far, see [the changelog](../CHANGELOG.md).
