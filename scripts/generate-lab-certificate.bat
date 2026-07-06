@echo off
setlocal
if "%TLS_KEYSTORE_PASSWORD%"=="" (
  echo ERROR: Defina TLS_KEYSTORE_PASSWORD antes de ejecutar.
  exit /b 1
)
if not exist certs mkdir certs
if exist certs\payphone-lab.p12 (
  echo ERROR: El almacen ya existe. No se sobrescribe para evitar perder llaves.
  exit /b 1
)
keytool -genkeypair -alias payphone-lab -keyalg RSA -keysize 2048 -sigalg SHA256withRSA -validity 90 -storetype PKCS12 -keystore certs\payphone-lab.p12 -storepass "%TLS_KEYSTORE_PASSWORD%" -keypass "%TLS_KEYSTORE_PASSWORD%" -dname "CN=payphone-lab.local, OU=Laboratorio SGSI, O=ESPE, L=Sangolqui, ST=Pichincha, C=EC" -ext "SAN=dns:payphone-lab.local,ip:127.0.0.1"
if errorlevel 1 exit /b 1
keytool -list -v -keystore certs\payphone-lab.p12 -storepass "%TLS_KEYSTORE_PASSWORD%" > certs\certificate-inventory.txt
certutil -hashfile certs\payphone-lab.p12 SHA256 > certs\keystore-SHA256.txt
echo Certificado de laboratorio creado. No copie el archivo .p12 a las evidencias compartidas.
endlocal
