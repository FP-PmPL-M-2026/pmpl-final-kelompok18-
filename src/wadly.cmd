@echo off
setlocal
if exist "%LOCALAPPDATA%\Python\bin\python.exe" (
    "%LOCALAPPDATA%\Python\bin\python.exe" "%~dp0wadly.py" %*
) else (
    python "%~dp0wadly.py" %*
)
