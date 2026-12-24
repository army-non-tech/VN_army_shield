@echo off
setlocal EnableExtensions
chcp 65001 >nul

cd /d "%~dp0"
set "PYTHONPATH=%~dp0src"
set "PYTHONIOENCODING=utf-8"

echo ============================================================================
echo   VN_army_shield - CAP NHAT VAN BAN PDF CUC BO (OFFLINE-FIRST)
echo   Thu muc: %~dp0
echo   Luu y: KHONG tu dong commit hay day len GitHub.
echo ============================================================================
echo.

where python >nul 2>&1
if errorlevel 1 (
    echo [LOI] Khong tim thay Python trong PATH. Vui long cai Python 3.11+ roi thu lai.
    echo.
    pause
    exit /b 1
)

echo [1/3] Dang quet thu muc corpus\raw\ va cap nhat DANH_MUC_VAN_BAN.md...
python -m vnarmy_shield sync-corpus --repo-root "."
if errorlevel 1 (
    echo.
    echo [LOI] Buoc dong bo corpus\raw that bai. Vui long kiem tra thong bao phia tren.
    pause
    exit /b 1
)
echo.

echo [2/3] Dang bien dich lai 6 bo adapter AI Agent va knowledge\coverage-matrix.md...
python -m vnarmy_shield build-adapters --repo-root "."
if errorlevel 1 (
    echo.
    echo [LOI] Buoc bien dich adapter that bai.
    pause
    exit /b 1
)
echo.

echo [3/3] Dang kiem tra toan ven kho (schema, SHA-256, quy tac, adapter)...
python -m vnarmy_shield validate --repo-root "." --check-adapters
if errorlevel 1 (
    echo.
    echo [LOI] Kiem tra toan ven phat hien loi. Vui long xem chi tiet phia tren.
    pause
    exit /b 1
)
echo.

echo ============================================================================
echo   [HOAN TAT] Da cap nhat toan bo noi dung cuc bo thanh cong!
echo   - Danh muc: corpus\raw\DANH_MUC_VAN_BAN.md
echo   - Ho so:    registry\documents.yaml, registry\curation-decisions.yaml
echo   - Ma tran:  knowledge\coverage-matrix.md va 6 adapter trong adapters\
echo.
echo   [CHU Y] Thay doi CHUA duoc dong bo len GitHub.
echo   Chi day len GitHub khi ban kiem tra va xac nhan trong Antigravity.
echo ============================================================================
echo.
pause
exit /b 0
