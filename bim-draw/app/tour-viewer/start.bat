@echo off
rem Starts the virtual tour on a local web server and opens it in the browser.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0serve.ps1"
pause
