@echo off
REM Docker management script for Windows CMD

if "%1"=="" goto help
if "%1"=="help" goto help
if "%1"=="build" goto build
if "%1"=="build-nocache" goto build-nocache
if "%1"=="up" goto up
if "%1"=="down" goto down
if "%1"=="restart" goto restart
if "%1"=="logs" goto logs
if "%1"=="clean" goto clean
goto help

:help
echo Available commands:
echo   docker.bat build         - Build Docker images
echo   docker.bat build-nocache - Build Docker images without cache
echo   docker.bat up            - Start containers
echo   docker.bat down          - Stop containers
echo   docker.bat restart       - Restart containers
echo   docker.bat logs          - View container logs
echo   docker.bat clean         - Stop containers and remove volumes
goto end

:build
echo Building Docker images...
docker-compose build
goto end

:build-nocache
echo Building Docker images without cache...
docker-compose build --no-cache
goto end

:up
echo Starting containers...
docker-compose up -d
echo.
echo Agent is running at http://localhost:8501
goto end

:down
echo Stopping containers...
docker-compose down
goto end

:restart
echo Restarting containers...
docker-compose restart
goto end

:logs
echo Viewing logs (Ctrl+C to exit)...
docker-compose logs -f
goto end

:clean
echo Stopping containers and removing volumes...
docker-compose down -v
goto end

:end
