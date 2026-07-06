@echo off
setlocal
set LAB_MODE=false
if "%DB_PASSWORD%"=="" (
  echo ERROR: Defina DB_PASSWORD.
  exit /b 1
)
if "%TLS_KEYSTORE_PASSWORD%"=="" (
  echo ERROR: Defina TLS_KEYSTORE_PASSWORD.
  exit /b 1
)
set TLS_KEYSTORE=./certs/payphone-lab.p12
java -Xms256m -Xmx768m -jar payphone-lab.jar --spring.config.additional-location=file:./application-tls.properties
endlocal
