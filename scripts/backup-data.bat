@echo off
setlocal
if not exist data (
  echo ERROR: No existe la carpeta data. Ejecute desde C:\PayPhoneLab.
  exit /b 1
)
if not exist backups mkdir backups
for /f "tokens=1-4 delims=/ " %%a in ("%date%") do set FECHA=%%d%%b%%c
for /f "tokens=1-3 delims=:,. " %%a in ("%time%") do set HORA=%%a%%b%%c
set HORA=%HORA: =0%
set DESTINO=backups\payphone-data-%FECHA%-%HORA%
mkdir "%DESTINO%"
copy /y data\* "%DESTINO%\" >nul
certutil -hashfile "%DESTINO%\payphone-lab.mv.db" SHA256 > "%DESTINO%\SHA256.txt"
if errorlevel 1 (
  echo ERROR: No fue posible completar o verificar el respaldo.
  exit /b 1
)
echo Respaldo creado en %DESTINO%
echo Conserve SHA256.txt como evidencia de integridad.
endlocal
