@echo off
rem Joulupukki - krok 1: lektor EN klonem glosu autora (Chatterbox Multilingual, przepis teatru papierowego jak w "Imamie":
rem probka ref_en_teatr_nizej_0.25pt.wav, jedno podejscie na kwestie, Whisper sprawdza, potem 6% szybciej i pauzy o 15% krotsze).
rem Gotowe kwestie zostaja: przerwane nagrywanie wznawia sie od miejsca przerwania. Wynik: output\joulupukki\lektor_en
chcp 65001 >nul
cd /d "%~dp0..\..\.."
where ffmpeg >nul 2>nul || (echo Brak ffmpeg w PATH. Zainstaluj: winget install Gyan.FFmpeg i otworz nowe okno. & pause & exit /b 1)
set "PROMPT=%CD%\pilot\assets\ref_en_teatr_nizej_0.25pt.wav"
if not exist "%PROMPT%" (echo Brak probki glosu pilot\assets\ref_en_teatr_nizej_0.25pt.wav - jest w paczce, rozpakuj cala paczke. & pause & exit /b 1)
set "PROBKA=%PROMPT%"
set JEZYK=en
set SILNIK=chatterbox
set TEATR=1
set ZIARNA=42
set TEATR_TEMPO=1.06
set PAUZY_SKALA=0.85
set PYTHONIOENCODING=utf-8

rem srodowisko resemble-enhance (suche studyjne brzmienie) - osobne, inne wersje bibliotek niz Chatterbox
set "LEKTOR_ENHANCE=%CD%\.venv-enhance\Scripts\python.exe"
if exist "%LEKTOR_ENHANCE%" goto tts
echo Tworze srodowisko resemble-enhance (jednorazowo, kilka GB: PyTorch z CUDA)...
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
echo Tworze srodowisko lektora (jednorazowo, kilka GB: PyTorch z CUDA i Chatterbox)...
py -3.11 -m venv .venv-tts || (echo Potrzebny Python 3.11: winget install Python.Python.3.11 & pause & exit /b 1)
"%TTS%" -m pip install --upgrade pip
"%TTS%" -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
"%TTS%" -m pip install chatterbox-tts==0.1.7 soundfile

:nagraj
"%TTS%" -c "import torch; print('karta:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'BRAK - nagrywanie na procesorze bedzie bardzo wolne')"
echo [1/2] Lektor: 35 kwestii, Whisper, obrobka...
"%TTS%" -I output\joulupukki\lektor_en.py || (echo Nagrywanie przerwane - uruchom jeszcze raz, gotowe kwestie zostaja. & pause & exit /b 1)
echo [2/2] Kontrola uciec na koncach kwestii...
"%LEKTOR_ENHANCE%" -I docos\uciecia_lektora.py output\joulupukki\lektor_en
echo.
echo Lektor gotowy w output\joulupukki\lektor_en. Odsluchaj kilka kwestii (Joulupukki, Gavle, Korvatunturi), potem 2_renderuj_film.bat.
pause
