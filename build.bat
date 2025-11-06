@echo off
echo Criando o executável...

:: Remove a pasta dist se existir
if exist "dist" rmdir /s /q dist

:: Cria o executável usando o arquivo .spec
pyinstaller --clean --noconfirm build.spec

echo.
echo Compilação concluída!
echo O executável está na pasta 'dist/ScoreAmbiental/'
echo.
pause
