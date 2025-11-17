@echo off
REM UV Command Wrapper for Windows
REM This batch file allows you to run 'uv' from any command prompt
REM Place this file (uv.bat) in a directory in your PATH or use it directly

python -m uv %*
