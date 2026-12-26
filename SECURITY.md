# Security

**Please do not open a public issue for a weakness.** Press [Report a vulnerability](https://github.com/pikachu8240/StillCue/security/advisories/new) instead: only the owner sees it. Write your version, the steps, and what could go wrong. If that page does not open for you, open an issue that says only that you found a weakness, without the details, and the owner will answer.

| Version | Gets fixes |
|---|---|
| The [newest release](https://github.com/pikachu8240/StillCue/releases/latest) | Yes |
| Older ones | No: update from Settings, Updates |

## Is my download the real one?
Only the files in [Releases](https://github.com/pikachu8240/StillCue/releases) are ours. Each release has a `SHA256SUMS.txt`. In PowerShell:
```powershell
Get-FileHash .\StillCue_Setup.exe -Algorithm SHA256
```
The long number has to be the one in that file. The installer is not signed yet, so Windows warns about it.

What the program reads and sends is on the [privacy page](docs/PRIVACY.md).
