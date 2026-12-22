# Records the integrity check and the full run. Run from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 560
Set Padding 30
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 -I make_provenance.py --verify" Sleep 500ms Enter
Sleep 4s
Type "clear" Enter
Type "python3 -I run_all.py" Sleep 500ms Enter
Sleep 32s
