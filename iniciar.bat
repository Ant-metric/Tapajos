@echo off
rem Abre o site do Açougue Tapajós. Não use o Live Server: o site precisa deste servidor.
cd /d "%~dp0"
where py >nul 2>nul && (py -3 serve.py) || (python serve.py)
pause
