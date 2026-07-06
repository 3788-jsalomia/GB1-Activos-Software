@echo off
set LAB_MODE=false
if "%DB_PASSWORD%"=="" set DB_PASSWORD=Cambiar-Clave-Base-Local
java -Xms256m -Xmx768m -jar payphone-lab.jar
