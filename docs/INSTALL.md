[Home](../README.md) · [PDF guide](StillCue_Guide_en.pdf) · **Install** · [Features](FEATURES.md) · [Videos](VIDEOS.md) · [Themes](THEMES.md) · [Settings](SETTINGS.md) · [Reference](REFERENCE.md) · [About](ABOUT.md) · [Privacy](PRIVACY.md) · [العربية](INSTALL.ar.md)

# Install StillCue
It takes about a minute. You need Windows 10 (2004 or newer) or Windows 11, 64-bit, and about 400 MB of space. No administrator rights, no account.

<p align="center"><a href="https://github.com/pikachu8240/StillCue/releases/latest/download/StillCue_Setup.exe"><img src="img/get-en.png" height="52" alt="Download for Windows"></a></p>

**On this page:** [step by step](#steps) · [the first start](#first) · [other ways to install](#ways) · [is my file the real one?](#check) · [update](#update) · [a new PC](#move) · [remove](#remove) · [if something goes wrong](#help)

<a id="steps"></a>
## Step by step

### 1. Download the file
Press the button above, or take `StillCue_Setup.exe` from the [newest release](https://github.com/pikachu8240/StillCue/releases/latest). It is 92 MB. The two files named "Source code" beside it are added by GitHub and hold only these pages, so you do not need them.

<a id="blue"></a>
### 2. Open it, and pass the blue window
Windows may show a blue window, because the installer has no paid signature yet and few people have downloaded it. Press **More info**, and then **Run anyway**. If you would like to be sure first, [check the file](#check).

<p><img src="img/en/setup-blue.webp" alt="Where to press in the blue window" width="86%"></p>
<sub>A drawing of the two steps. The real window may look a little different.</sub>

### 3. The desktop shortcut
Leave the tick if you want an icon on the desktop, and press **Next**. If it asks for a folder first, leave it as it is.

<p><img src="img/en/setup-1.webp" alt="The page for the shortcut" width="620"></p>

### 4. Install
Press **Install**.

<p><img src="img/en/setup-2.webp" alt="Ready to install" width="620"></p>

### 5. Wait a moment
The bar fills in about 20 seconds.

<p><img src="img/en/setup-3.webp" alt="Installing" width="620"></p>

### 6. Finish
Leave **Open StillCue now** ticked and press **Finish**.

<p><img src="img/en/setup-4.webp" alt="Finished" width="620"></p>

<a id="first"></a>
## The first start
Three short steps, once. Nothing is read before the last one.

<p align="center"><img src="img/videos/start-en.webp" width="800" alt="The first start"></p>

**Step 1: the look, the language, and whether it starts with Windows.**

<p><img src="img/en/welcome.webp" alt="Step 1: the look, the language, and whether it starts with Windows." width="56%"></p>

**Step 2: what you use the PC for. The island starts with what fits.**

<p><img src="img/en/welcome-uses.webp" alt="Step 2: what you use the PC for. The island starts with what fits." width="56%"></p>

**Step 3: what it may read. Everything can stay off.**

<p><img src="img/en/welcome-access.webp" alt="Step 3: what it may read. Everything can stay off." width="56%"></p>

Then rest the pointer on the island at the top of the screen, and it opens. That is all.

<a id="ways"></a>
## Other ways to install

| Way | For whom | How |
|---|---|---|
| **The installer** | Everyone | The steps above |
| **Without questions** | More than one PC | Run it with `/SILENT`: it installs with the usual choices and shows only the bar |
| **From PowerShell** | Those who like to type | The lines below: they download it, show its number to compare, and open it |
| **From the old StillCue** | If you have one already | Settings, Updates: one press |

```powershell
$f = "$env:TEMP\StillCue_Setup.exe"
Invoke-WebRequest "https://github.com/pikachu8240/StillCue/releases/latest/download/StillCue_Setup.exe" -OutFile $f
Get-FileHash $f -Algorithm SHA256
Start-Process $f
```

It is not in the Microsoft Store yet.

<a id="check"></a>
## Is my file the real one?
Only the file on this page is ours. In the folder of the download, open PowerShell and run the line below. The long number has to be the one in `SHA256SUMS.txt` on the [release page](https://github.com/pikachu8240/StillCue/releases/latest).

```powershell
Get-FileHash .\StillCue_Setup.exe -Algorithm SHA256
```

<a id="update"></a>
## Update
StillCue looks for a new version by itself every day. When one is out, the island says so, once a day until you update, and a red dot stays on the gear. Settings, Updates shows what is new and how big it is; one press downloads it, checks its SHA-256 and installs it, and your settings and lists stay. Only the version number is asked for, and nothing about you is sent. You can turn the daily check off, ask by hand, or run a newer installer over the old one.

<p><img src="img/en/settings-update.webp" alt="Updates" width="78%"></p>

<a id="move"></a>
## Move to a new PC
StillCue packs what you made into one file, and reads it back on the other PC. Nothing goes over the internet: you carry the file yourself, on a flash drive or in your own cloud folder.

| Goes in the file | Stays behind |
|---|---|
| Settings, look and layout | AI keys |
| Tasks, notes, reminders, meetings | Your Google sign-in |
| Modes, rules, text shortcuts | The clipboard history |
| A list of your programs | The programs themselves and your files |

1. On the old PC: Settings, **Move to a new PC**, and save the file.
2. Take the file to the new PC and install StillCue there.
3. In the first window press **I have a file from my old PC** and choose it.
4. It can then install the programs on your list. Choose the ones you want.
5. Sign in to Google and type your AI keys again, if you use them.

The file is not encrypted, so keep it to yourself.

<p><img src="img/en/settings-move.webp" alt="Move to a new PC" width="78%"></p>

<a id="remove"></a>
## Remove it
Windows Settings, Apps, StillCue, Uninstall. It asks whether to delete your saved tasks, notes and settings too; choose No if you may come back. Windows' taskbar returns by itself.

<a id="help"></a>
## If something goes wrong

| What you see | What to do |
|---|---|
| "This app can't run on your PC" | It needs 64-bit Windows 10 (2004 or newer) or 11 |
| The browser kept the file back | Choose Keep in its list of downloads, after you have [checked](#check) that it came from this page |
| No island after installing | Open StillCue from the Start menu. Games and films on the whole screen hide it |
| The island is there, the dock is not | Settings, Taskbar, and turn the dock on |
| A shortcut does nothing | Another program holds it. Change it in Settings, Behaviour |

Still stuck? [Write to us](https://github.com/pikachu8240/StillCue/issues/new/choose) with your Windows version and what you saw.
