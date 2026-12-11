@echo off
rem Warren Buffett - krok 2: render koncowy 1080p (CRF 17, x264 slow - jak "Imam") i zlozenie filmu z lektorem, muzyka i efektami.
rem Dlugosci ujec biora sie z nagran lektora (output\warren-buffett\lektor_en), wiec najpierw 1_nagraj_lektora.bat.
rem Muzyka i efekty (probka zatwierdzona 11.12.2026) licza sie tu z nagran lektora (efekty.py), zeby zdarzenia trafily w slowa.
rem Film bez muzyki i efektow: set BEZ_MUZYKI=1 przed uruchomieniem.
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
set "WLASNE_BEZ_MUZYKI=%BEZ_MUZYKI%"
if defined BEZ_MUZYKI echo Uwaga: BEZ_MUZYKI=1 - film z samym lektorem, bez muzyki i efektow.
echo [1/4] Czy lektor jest z tej wersji rozpiski...
set BEZ_MUZYKI=1
"%PY%" -I output\warren-buffett\zloz.py --sprawdz || (echo Najpierw 1_nagraj_lektora.bat. & pause & exit /b 1)
set "BEZ_MUZYKI=%WLASNE_BEZ_MUZYKI%"
if not defined BEZ_MUZYKI echo [2/4] Muzyka i efekty z nagran lektora, ok. 4 min, do output\warren-buffett\dzwiek_en...
if not defined BEZ_MUZYKI "%PY%" -I output\warren-buffett\efekty.py || (pause & exit /b 1)
echo [3/4] Klipy 1080p (PROCESY=%PROCESY%) do klipy_warren_buffett_1080p...
"%PY%" -I output\warren-buffett\render.py klipy klipy_warren_buffett_1080p || (pause & exit /b 1)
echo [4/4] Film: obraz i dzwiek...
"%PY%" -I output\warren-buffett\zloz.py klipy_warren_buffett_1080p Warren_Buffett_1080p_YouTube.mp4 || (pause & exit /b 1)
echo Gotowe: Warren_Buffett_1080p_YouTube.mp4
pause
