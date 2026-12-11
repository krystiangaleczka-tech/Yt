@echo off
rem NVIDIA - krok 2: render koncowy 1080p (CRF 17, x264 slow) i zlozenie filmu z lektorem, muzyka i efektami.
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
echo [1/4] Generowanie / odswiezanie muzyki i efektow pod dlugosc nagran lektora...
"%PY%" -I output\nvidia\dzwiek_baza.py || (pause & exit /b 1)
"%PY%" -I output\nvidia\efekty.py || (pause & exit /b 1)
echo [2/4] Sprawdzenie zgodnosci lektora i dzwieku z rozpiska...
"%PY%" -I output\nvidia\zloz.py --sprawdz || (echo Najpierw uruchom 1_nagraj_lektora.bat. & pause & exit /b 1)
echo [3/4] Klipy 1080p (PROCESY=%PROCESY%) do klipy_nvidia_1080p...
"%PY%" -I output\nvidia\render.py klipy klipy_nvidia_1080p || (pause & exit /b 1)
echo [4/4] Zlozenie filmu YouTube: obraz + lektor + muzyka + efekty...
"%PY%" -I output\nvidia\zloz.py klipy_nvidia_1080p NVIDIA_One_Free_GPU_1080p_YouTube.mp4 || (pause & exit /b 1)
echo Gotowe: NVIDIA_One_Free_GPU_1080p_YouTube.mp4
pause
