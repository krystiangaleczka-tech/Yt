@echo off
rem NINTENDO - krok 1: lektor EN klonem glosu autora (Chatterbox Multilingual, przepis teatru papierowego:
rem probka ref_en_teatr_nizej_0.25pt.wav, jedno podejscie na kwestie, Whisper sprawdza, potem 6% szybciej i pauzy -15%).
rem Gotowe kwestie zostaja: przerwane nagrywanie wznawia sie od miejsca przerwania. Wynik: output\nintendo\lektor_en
chcp 65001 >nul
cd /d "%~dp0..\..\.."
where ffmpeg >nul 2>nul || (echo Brak ffmpeg w PATH. Zainstaluj: winget install Gyan.FFmpeg i otworz nowe okno. & pause & exit /b 1)
set "PROMPT=%CD%\pilot\assets\ref_en_teatr_nizej_0.25pt.wav"
if not exist "%PROMPT%" (echo Brak probki glosu pilot\assets\ref_en_teatr_nizej_0.25pt.wav - skopiuj ja z folderu, z ktorego nagrywales NVIDIE. & pause & exit /b 1)
set "PROBKA=%PROMPT%"
set JEZYK=en
set SILNIK=chatterbox
set TEATR=1
set ZIARNA=42
set TEATR_TEMPO=1.08
set PAUZY_SKALA=0.65
set PYTHONIOENCODING=utf-8

set "LEKTOR_ENHANCE=%CD%\.venv-enhance\Scripts\python.exe"
if exist "%LEKTOR_ENHANCE%" goto tts
echo Tworze srodowisko resemble-enhance (jednorazowo, PyTorch z CUDA)...
py -3.11 -m venv .venv-enhance || (echo Potrzebny Python 3.11: winget install Python.Python.3.11 & pause & exit /b 1)
"%LEKTOR_ENHANCE%" -m pip install --upgrade pip
"%LEKTOR_ENHANCE%" -m pip install torch==2.4.1 torchaudio==2.4.1 --index-url https://download.pytorch.org/whl/cu124
"%LEKTOR_ENHANCE%" -m pip install resemble-enhance==0.0.1 --no-deps
"%LEKTOR_ENHANCE%" -m pip install -r requirements-enhance.txt

:tts
set "TTS=%USERPROFILE%\.zombie-tts\venv\Scripts\python.exe"
if exist "%TTS%" goto nagraj
set "TTS=%CD%\.venv-tts\Scripts\python.exe"
if exist "%TTS%" goto nagraj
echo Tworze srodowisko lektora (jednorazowo, PyTorch z CUDA i Chatterbox)...
py -3.11 -m venv .venv-tts || (echo Potrzebny Python 3.11: winget install Python.Python.3.11 & pause & exit /b 1)
"%TTS%" -m pip install --upgrade pip
"%TTS%" -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
"%TTS%" -m pip install chatterbox-tts==0.1.7 soundfile

:nagraj
echo [1/4] Nagrywanie 82 kwestii EN (output\nintendo\lektor_en)...
"%TTS%" -X utf8 -I output\nintendo\lektor_en.py %* || (pause & exit /b 1)
echo [2/4] Obrobka studyjna teatru (tempo %TEATR_TEMPO%, pauzy %PAUZY_SKALA%)...
"%LEKTOR_ENHANCE%" -X utf8 -I docos\lektor_studio.py podejscia output\nintendo\lektor_en --teatr || (pause & exit /b 1)
echo [3/4] Kontrola uciec koncowek...
"%LEKTOR_ENHANCE%" -X utf8 -I docos\uciecia_lektora.py output\nintendo\lektor_en || echo Sa uwagi powyzej: te kwestie nagramy jeszcze raz.

set "ALIGN=%CD%\.venv-align\Scripts\python.exe"
if exist "%ALIGN%" goto slowa
echo Tworze srodowisko do czasow slow (jednorazowo)...
py -3.11 -m venv .venv-align || (pause & exit /b 1)
"%ALIGN%" -m pip install --upgrade pip
"%ALIGN%" -m pip install faster-whisper

:slowa
echo [4/4] Czasy slow (na nich stoja wydarzenia w ujeciach)...
"%ALIGN%" -X utf8 -I output\nintendo\lektor_en.py --slowa || echo Kwestie oznaczone SLABA nagramy jeszcze raz.
echo Gotowe: output\nintendo\lektor_en\
echo Do repo ida tylko pliki .json z tego folderu. Nagran .wav nie wysylaj.
pause
