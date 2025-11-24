# Docker management script for PowerShell

param(
    [Parameter(Position=0)]
    [string]$Command = "help"
)

function Show-Help {
    Write-Host "Available commands:" -ForegroundColor Cyan
    Write-Host "  .\docker.ps1 build         - Build Docker images"
    Write-Host "  .\docker.ps1 build-nocache - Build Docker images without cache"
    Write-Host "  .\docker.ps1 up            - Start containers"
    Write-Host "  .\docker.ps1 down          - Stop containers"
    Write-Host "  .\docker.ps1 restart       - Restart containers"
    Write-Host "  .\docker.ps1 logs          - View container logs"
    Write-Host "  .\docker.ps1 clean         - Stop containers and remove volumes"
}

switch ($Command.ToLower()) {
    "build" {
        Write-Host "Building Docker images..." -ForegroundColor Green
        docker-compose build
    }
    "build-nocache" {
        Write-Host "Building Docker images without cache..." -ForegroundColor Green
        docker-compose build --no-cache
    }
    "up" {
        Write-Host "Starting containers..." -ForegroundColor Green
        docker-compose up -d
        Write-Host "`nAgent is running at http://localhost:8501" -ForegroundColor Cyan
    }
    "down" {
        Write-Host "Stopping containers..." -ForegroundColor Yellow
        docker-compose down
    }
    "restart" {
        Write-Host "Restarting containers..." -ForegroundColor Yellow
        docker-compose restart
    }
    "logs" {
        Write-Host "Viewing logs (Ctrl+C to exit)..." -ForegroundColor Cyan
        docker-compose logs -f
    }
    "clean" {
        Write-Host "Stopping containers and removing volumes..." -ForegroundColor Red
        docker-compose down -v
    }
    default {
        Show-Help
    }
}
