@echo off
cd /d "%~dp0"
if not exist build mkdir build
python -m unittest || exit /b 1
call :one vector_small 1000-2006 || exit /b 1
call :one vector_hex 1100-2106 || exit /b 1
call :one vector_mixed 1200-2206 || exit /b 1
exit /b 0

:one
python -m src.assembler examples\%1.csv build\%1.bin || exit /b 1
python -m src.interpreter build\%1.bin build\%1.xml %2
exit /b %errorlevel%
