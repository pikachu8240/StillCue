[Home](../README.md) · [Features](FEATURES.md) · [Themes](THEMES.md) · [Settings](SETTINGS.md) · [Reference](REFERENCE.md) · **Inside StillCue** · [Privacy](PRIVACY.md) · [العربية](ABOUT.ar.md)

# Inside StillCue
StillCue is a program for Windows 10 and 11. It puts a small island at the top of the screen, like the one on an iPhone, and a dock at the bottom in place of the taskbar. The island shows what is happening now; rest the pointer on it and it opens into 28 tabs of everyday tools, in four groups: Home, My day, Tools and PC.

It is for people who jump between many small programs all day: a clipboard manager, a screen recorder, a file converter, a to-do list, a volume mixer. Here they are one program with one look, in Arabic and English.

## In numbers
| | |
|---|---|
| Features | 54, in 28 tabs (four groups), the closed island and the dock |
| Themes | 77 ready, plus your own colours or your wallpaper's |
| Settings | 36 pages, with a search box; every tab and extra can be turned off |
| Languages | Arabic and English, chosen separately for the island and the settings |
| Shortcuts | 9, all of which can be changed |
| Installer | 81 MB, and 264 MB once installed |
| Memory | about 30 MB at rest, about 145 MB while open |
| Processor | about 0.3 % at rest |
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

## How it is made
```mermaid
flowchart LR
  Win["Windows"] --> S["Services: music, sound, files, notifications, battery"]
  Net["Weather, wallpapers, updates (only when used)"] --> S
  S --> H["Hub: what is going on now"]
  H --> I["Island and its 28 tabs"]
  H --> D["Dock"]
  H --> K["Desktop cards"]
  S <--> F["Your data, on this PC"]
  G["Keeper: starts it again if it stops"] -.-> H
```
| Part | What it does |
|---|---|
| The island | One window that changes between closed, popup and open |
| The tabs | 28 pages. Each is only built when you first open it, so the program stays light |
| The dock | Reads your pinned programs from Windows, and hides the taskbar only while it runs |
| The services | Music, sound, notifications, files, calendar and the rest, working behind the tabs |
| Your data | Kept in `%LOCALAPPDATA%\StillCue\data` on your PC. |

It is written in Python with Qt 6 (PySide6), about 27,000 lines. FFmpeg handles film and sound, and Whisper turns speech into words on the PC. All parts by others are in [NOTICES](../NOTICES.txt).

The source code is private. This repository holds the downloads, the guide and the issues.

## How it is tested
- 68 checks run the finished program on Windows, from opening every tab to converting real files.
- 271 smaller tests cover single parts, and both kinds are run before a version goes out.
- A test with a real pointer opens every tab and uses it the way a person would.
- On a clean Windows, the version before is installed and replaced by the new one: it must open again by itself, with everything saved still there.
- Each release has a `SHA256SUMS.txt`, and the program checks a new version against it before installing.

## What it does not do, and what is not tried yet
- The installer is not signed, so Windows shows a blue warning the first time.
- The meeting summary and quick AI answers need your own key.
- Outlook and Apple calendars can be read, not changed.
- It has not been tried yet on Windows 10, on two screens at once, or with a real Google account. If you try one of these, [tell us how it went](https://github.com/pikachu8240/StillCue/issues/new/choose).

## What comes next
A signed installer or a Microsoft Store version, so that the warning goes away. For what has changed so far, see [the changelog](../CHANGELOG.md) and [how it was made](STAGES.md).
