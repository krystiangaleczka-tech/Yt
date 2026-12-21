@echo off
rem Warren Buffett - lektor EN: Chatterbox Turbo (MIT) ze znacznikami emocji z aktorskie_en.json, klon glosu autora
rem (probka ref_en_teatr_nizej_0.25pt.wav), sposob studyjny: 3 podejscia na kwestie (ziarna 42, 7, 123), Whisper sprawdza,
rem wybor podejscia z oddechem na przecinkach, potem przepis teatru (tempo TEATR_TEMPO, pauzy PAUZY_SKALA).
rem Turbo wygral porownanie A/B na tym PC (11.11.2026, "Pierwszy cesarz": podobienstwo 0,945 z emocjami).
chcp 65001 >nul
cd /d "%~dp0..\..\.."
set "PROMPT=%CD%\pilot\assets\ref_en_teatr_nizej_0.25pt.wav"
set "PROBKA=%PROMPT%"
set "AKTORSKIE=%CD%\output\warren-buffett\aktorskie_en.json"
set JEZYK=en
set SILNIK=turbo
set TEATR=1
if not defined ZIARNA set ZIARNA=42,7,123
if not defined TEATR_TEMPO set TEATR_TEMPO=1.0
if not defined PAUZY_SKALA set PAUZY_SKALA=0.85
set PYTHONIOENCODING=utf-8
if not defined TURBO set "TURBO=F:\claude\modele\chatterbox-turbo"
if not defined LEKTOR_ENHANCE set "LEKTOR_ENHANCE=F:\claude\.venv-enhance\Scripts\python.exe"
set "TTS=%USERPROFILE%\.zombie-tts\venv\Scripts\python.exe"
"%TTS%" -X utf8 -I output\warren-buffett\lektor_en.py %* || exit /b 1
"%LEKTOR_ENHANCE%" -X utf8 -I docos\uciecia_lektora.py output\warren-buffett\lektor_en
