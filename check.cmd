@echo off
rem Run this before you send a change. It uploads nothing.
cd /d "%~dp0"
set PY=python
where py >nul 2>nul && set PY=py -3
%PY% -I tools\wikicheck\wikicheck.py || goto bad
%PY% tools\pages.py --write || goto bad
%PY% -m mkdocs --version >nul 2>nul || goto nobuild
%PY% -m mkdocs build --strict || goto bad
%PY% -I tools\link_preview.py site || goto bad
echo.
echo All good. Commit your change.
pause
exit /b 0
:nobuild
echo.
echo The files are fine. To test the site too: %PY% -m pip install -r requirements.txt
pause
exit /b 0
:bad
echo.
echo Stopped. Fix the lines above and run this again.
pause
exit /b 1
