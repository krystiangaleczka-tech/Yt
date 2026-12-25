@echo off
rem Film o Brasie - krok 2: render koncowy 1440p (CRF 21, x264 slow; Podrecznik - Publikacja) i zlozenie filmu z lektorem, muzyka i efektami.
rem Przerwany render mozna uruchomic ponownie: gotowe klipy zostaja.
chcp 65001 >nul
cd /d "%~dp0..\..\.."
where ffmpeg >nul 2>nul || (echo Brak ffmpeg w PATH. Zainstaluj: winget install Gyan.FFmpeg i otworz nowe okno. & pause & exit /b 1)
set "PY=%CD%\.venv-render\Scripts\python.exe"
if exist "%PY%" goto dalej
echo Tworze srodowisko renderu (jednorazowo: numpy, pillow, soundfile)...
py -3.11 -m venv .venv-render || (echo Potrzebny Python 3.11: winget install Python.Python.3.11 & pause & exit /b 1)
"%PY%" -m pip install --upgrade pip
"%PY%" -m pip install numpy pillow soundfile
:dalej
set JEZYK=en
set FILM=1
set ROZDZIELCZOSC=1440
set CRF=21
set PRESET=slow
set PYTHONIOENCODING=utf-8
if not defined PROCESY set PROCESY=4
echo [1/4] Paczka nagran (pierwszy raz pobiera ok. 820 MB) oraz muzyka i efekty pod nagranego lektora...
"%PY%" -X utf8 -I output\michelin\paczka.py pobierz || (pause & exit /b 1)
"%PY%" -X utf8 -I output\michelin\muzyka.py || (pause & exit /b 1)
"%PY%" -I output\michelin\efekty.py || (pause & exit /b 1)
echo [2/4] Sprawdzenie zgodnosci lektora i dzwieku z rozpiska...
"%PY%" -I output\michelin\zloz.py --sprawdz || (echo Najpierw uruchom 1_nagraj_lektora.bat. & pause & exit /b 1)
echo [3/4] Klipy 1440p (PROCESY=%PROCESY%) do klipy_bras_1440p...
"%PY%" -I output\michelin\render.py klipy klipy_bras_1440p || (pause & exit /b 1)
echo [4/4] Zlozenie filmu YouTube: obraz + lektor + muzyka + efekty...
"%PY%" -I output\michelin\zloz.py klipy_bras_1440p BRAS_1440p_YouTube.mp4 || (pause & exit /b 1)
echo Gotowe: BRAS_1440p_YouTube.mp4
pause
