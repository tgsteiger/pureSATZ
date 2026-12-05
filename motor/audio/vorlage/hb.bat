@echo off
rem Hoerbuch im Ordner audio\ - ohne Menue:  hb.bat   (zeigt alle Befehle)
rem Beispiele: hb.bat probe  -  hb.bat texte  -  hb.bat vertonen  -  hb.bat 0201 tempo=-5%%
cd /d "%~dp0.."
set PYTHONUTF8=1
set P=python
where python >nul 2>nul || set P=py
if exist .venv\Scripts\python.exe set P=.venv\Scripts\python.exe
"%P%" motor\audio\hoerbuch.py %*
