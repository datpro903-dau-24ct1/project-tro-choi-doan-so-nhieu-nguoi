@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo [1/2] Dang bien dich ma nguon...
if not exist "bin" mkdir "bin"
powershell -NoProfile -Command "$files = (Get-ChildItem -Path src,test -Recurse -Filter *.java).FullName; & javac -encoding UTF-8 -d bin -cp 'lib/junit-platform-console-standalone.jar;src;test' $files; exit $LASTEXITCODE"
if errorlevel 1 (
    echo Loi bien dich!
    pause
    exit /b 1
)

echo [2/2] Dang mo 2 cua so ClientUI va khoi chay GameServer tai cong 8888...
start "" javaw -cp bin doanso.ui.ClientUI
start "" javaw -cp bin doanso.ui.ClientUI
java -cp bin doanso.net.GameServer
