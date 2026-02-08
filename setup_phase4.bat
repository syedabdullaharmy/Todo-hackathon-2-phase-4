@echo off
title Phase IV Tools Installer - Hackathon 2
echo.
echo ==============================================
echo   Hackathon 2 - Phase IV Tools Installer
echo   (Docker, Chocolatey, kubectl, Helm, Minikube, kubectl-ai)
echo   Run as Administrator!
echo ==============================================
echo.

echo [1/7] Checking if running as Administrator...
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: Please run this file as Administrator!
    pause
    exit /b
)

echo [2/7] Checking/Installing Chocolatey...
where choco >nul 2>&1
if %errorLevel% neq 0 (
    echo Chocolatey not found - Installing...
    powershell -NoProfile -ExecutionPolicy Bypass -Command "[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
    
    echo Refreshing PATH for choco...
    set "PATH=%PATH%;%ProgramData%\chocolatey\bin"
) else (
    echo Chocolatey is already installed.
)

echo [2.5/7] Checking/Installing Git (Required for Krew)...
where git >nul 2>&1
if %errorLevel% neq 0 (
    echo Git not found - Checking default installation paths...
    if exist "C:\Program Files\Git\cmd\git.exe" (
        echo Git found at C:\Program Files\Git\cmd\
        set "PATH=%PATH%;C:\Program Files\Git\cmd"
    ) else (
        echo Git not found - Installing via Chocolatey...
        choco install git -y
        echo Refreshing PATH for git...
        set "PATH=%PATH%;C:\Program Files\Git\cmd;C:\Program Data\chocolatey\bin"
    )
) else (
    echo Git is already installed.
)

echo [3/7] Docker Desktop (Manual)
echo Download from:
echo https://www.docker.com/products/docker-desktop
echo Please install and restart before continuing...
pause

echo [4/7] Installing kubectl...
choco install kubernetes-cli -y

echo [5/7] Installing Helm...
choco install kubernetes-helm -y

echo [6/7] Installing Minikube...
choco install minikube -y

echo [7/7] Installing kubectl-ai (via Krew)...
powershell -NoProfile -ExecutionPolicy Bypass -Command "if (Get-Command kubectl -ErrorAction SilentlyContinue) { Write-Host 'Installing Krew...'; set-location $env:TEMP; curl.exe -fsSLO https://github.com/kubernetes-sigs/krew/releases/latest/download/krew-windows_amd64.tar.gz; tar -zxvf krew-windows_amd64.tar.gz; .\krew-windows_amd64.exe install krew; } else { Write-Host 'kubectl not found, skipping krew installation.' }"
set "PATH=%PATH%;%USERPROFILE%\.krew\bin"
kubectl krew install ai 2>nul

echo Installation Complete! Verify Installation
echo Run these commands manually to verify:
echo docker --version
echo choco --version
echo kubectl version --client
echo helm version
echo minikube version
echo kubectl ai --help
pause
