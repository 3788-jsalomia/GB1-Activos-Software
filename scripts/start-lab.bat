@echo off
echo ADVERTENCIA: modo vulnerable. Confirme que la VM usa una red host-only.
set /p CONFIRM=Escriba AISLADO para continuar:
if /I not "%CONFIRM%"=="AISLADO" exit /b 1
set LAB_MODE=true
if "%DB_PASSWORD%"=="" set DB_PASSWORD=lab-only
java -Xms256m -Xmx768m -jar payphone-lab.jar
