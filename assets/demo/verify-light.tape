# Records the chain check and the check of a synthetic page. Run from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 420
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 run_all.py" Sleep 500ms Enter
Sleep 4s
Type "python3 verificar.py https://example.org/a --html assets/demo/sample.html" Sleep 500ms Enter
Sleep 4s
