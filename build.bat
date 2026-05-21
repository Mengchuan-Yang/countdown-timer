@echo off
chcp 65001 >nul
echo ========================================
echo   倒计时器 - 打包工具
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未找到 Python，请先安装 Python 3.10+
    pause
    exit /b 1
)

REM Check PyInstaller
python -c "import PyInstaller" >nul 2>&1
if %errorlevel% neq 0 (
    echo [提示] 正在安装 PyInstaller...
    pip install pyinstaller
)

echo [1/2] 清理旧构建产物...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist "倒计时器.spec" del /q "倒计时器.spec"

echo [2/2] 开始打包...
pyinstaller --onefile --windowed --name "倒计时器" --clean countdown.py

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo   打包成功！
    echo   输出文件: dist\倒计时器.exe
    echo ========================================
) else (
    echo.
    echo [错误] 打包失败，请检查错误信息。
)

pause
