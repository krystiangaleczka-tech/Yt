@echo off
rem Gwiezdne wojny - krok 0: proba tempa lektora. 5 kwestii w dwoch czytaniach, obrobka z tempem 1.00 (bez przyspieszania).
rem Wynik do odsluchu: output\gwiezdne-wojny\lektor_proba_a i lektor_proba_b. Na koncu skrypt podaje dlugosc filmu przy kazdym czytaniu.
chcp 65001 >nul
cd /d "%~dp0..\..\.."
where ffmpeg >nul 2>nul || (echo Brak ffmpeg w PATH. Zainstaluj: winget install Gyan.FFmpeg i otworz nowe okno. & pause & exit /b 1)
set "PROMPT=%CD%\pilot\assets\ref_en_teatr_nizej_0.25pt.wav"
if not exist "%PROMPT%" (echo Brak probki glosu pilot\assets\ref_en_teatr_nizej_0.25pt.wav & pause & exit /b 1)
set "PROBKA=%PROMPT%"
set JEZYK=en
set SILNIK=chatterbox
set TEATR=1
set ZIARNA=42
set TEATR_TEMPO=1.00
set PAUZY_SKALA=1.0
set PYTHONIOENCODING=utf-8
set "LEKTOR_ENHANCE=%CD%\.venv-enhance\Scripts\python.exe"
set "TTS=%USERPROFILE%\.zombie-tts\venv\Scripts\python.exe"
if not exist "%TTS%" set "TTS=%CD%\.venv-tts\Scripts\python.exe"
if not exist "%TTS%" (echo Brak srodowiska lektora. Tworzy je output\nvidia\pc\1_nagraj_lektora.bat & pause & exit /b 1)
if not exist "%LEKTOR_ENHANCE%" (echo Brak srodowiska .venv-enhance. Tworzy je output\nvidia\pc\1_nagraj_lektora.bat & pause & exit /b 1)
set KLUCZE_PROBY=
for /f "usebackq delims=" %%k in (`"%LEKTOR_ENHANCE%" -X utf8 -I output\gwiezdne-wojny\proba_tempa.py klucze`) do set "KLUCZE_PROBY=%%k"
if "%KLUCZE_PROBY%"=="" (echo Nie udalo sie odczytac listy kwestii. & pause & exit /b 1)

echo [1/3] Czytanie A: ustawienia teatru jak w NVIDII...
set "LEKTOR_OUT=%CD%\output\gwiezdne-wojny\lektor_proba_a"
set EKSPRESJA=
"%TTS%" -X utf8 -I output\gwiezdne-wojny\lektor_en.py %KLUCZE_PROBY% || (pause & exit /b 1)
echo [2/3] Czytanie B: to samo, spokojniej...
set "LEKTOR_OUT=%CD%\output\gwiezdne-wojny\lektor_proba_b"
set EKSPRESJA=0.7
"%TTS%" -X utf8 -I output\gwiezdne-wojny\lektor_en.py %KLUCZE_PROBY% || (pause & exit /b 1)
echo [3/3] Pomiar...
"%LEKTOR_ENHANCE%" -X utf8 -I output\gwiezdne-wojny\proba_tempa.py || (pause & exit /b 1)
echo.
echo Odsluchaj oba katalogi i wybierz czytanie. Zwroc uwage na nazwisko Iger w kwestii d_sniadanie.
pause
