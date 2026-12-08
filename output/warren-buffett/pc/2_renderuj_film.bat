@echo off
rem Warren Buffett - krok 2: render koncowy 1080p (CRF 17, x264 slow - jak "Imam") i zlozenie filmu z lektorem.
rem Dlugosci ujec biora sie z nagran lektora (output\warren-buffett\lektor_en), wiec najpierw 1_nagraj_lektora.bat.
rem Muzyka i efekty: dopiero po zatwierdzeniu probki dzwieku - bez output\warren-buffett\dzwiek_en film ma sam lektor.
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
set ROZDZIELCZOSC=1080
set CRF=17
set PRESET=slow
set PYTHONIOENCODING=utf-8
if not defined PROCESY set PROCESY=4
if not exist "output\warren-buffett\dzwiek_en\muzyka.wav" set BEZ_MUZYKI=1
if defined BEZ_MUZYKI echo Uwaga: bez muzyki i efektow (dzwiek czeka na zatwierdzenie probki) - film z samym lektorem.
echo [1/3] Czy lektor jest z tej wersji rozpiski...
"%PY%" -I output\warren-buffett\zloz.py --sprawdz || (echo Najpierw 1_nagraj_lektora.bat. & pause & exit /b 1)
echo [2/3] Klipy 1080p (PROCESY=%PROCESY%) do klipy_warren_buffett_1080p...
"%PY%" -I output\warren-buffett\render.py klipy klipy_warren_buffett_1080p || (pause & exit /b 1)
echo [3/3] Film: obraz i lektor...
"%PY%" -I output\warren-buffett\zloz.py klipy_warren_buffett_1080p Warren_Buffett_1080p_YouTube.mp4 || (pause & exit /b 1)
echo Gotowe: Warren_Buffett_1080p_YouTube.mp4
pause
