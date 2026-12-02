@echo off
setlocal
cd /d "%~dp0"
set "PATH=C:\Program Files\Git\cmd;%PATH%"

if "%~1"=="" (
  echo.
  echo Uso: guardar "describe el cambio"
  echo Ejemplo: guardar "agregue validacion de rut"
  echo.
  exit /b 1
)

git add -A
git diff --cached --quiet
if not errorlevel 1 (
  echo No hay cambios nuevos. Subiendo lo que falte...
  git push
  exit /b %ERRORLEVEL%
)

git commit -m "%~1"
if errorlevel 1 (
  echo.
  echo No se pudo crear el commit. Si es tu primera vez en este computador, ejecuta:
  echo git config --global user.name "Tu Nombre"
  echo git config --global user.email "tu-correo"
  exit /b 1
)

git push
if errorlevel 1 (
  echo.
  echo No se pudo subir. Alguien mas cambio el repositorio.
  echo Ejecuta: git pull
  echo Si Git avisa de un conflicto, resuelvelo y vuelve a ejecutar guardar.
  exit /b 1
)

echo Listo. Cambios guardados en GitHub.
exit /b 0
