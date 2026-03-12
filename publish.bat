@echo off
chcp 65001 >nul
title 发布到GitHub

echo ============================================
echo    Paper Citation Assistant - GitHub发布工具
echo ============================================
echo.

REM 检查git是否安装
git --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Git，请先安装Git
    echo 下载地址: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo [1/5] 正在初始化Git仓库...
git init
echo.

echo [2/5] 正在添加文件...
git add .
echo.

echo [3/5] 正在提交更改...
git commit -m "Initial commit: Paper Citation Assistant v1.0.0

- Add citation analyzer module
- Add PDF highlighter module  
- Add report generator module
- Add documentation and examples
- Add tests"
echo.

echo [4/5] 正在配置远程仓库...
git remote add origin https://github.com/ifyou1434358471-bot/paper-citation-assistant.git 2>nul
if errorlevel 1 (
    echo 远程仓库已存在，更新URL...
    git remote set-url origin https://github.com/ifyou1434358471-bot/paper-citation-assistant.git
)
echo.

echo [5/5] 正在推送到GitHub...
git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo [错误] 推送失败！可能原因：
    echo 1. 未创建GitHub仓库，请先访问 https://github.com/new 创建
    echo 2. 需要身份验证，请检查GitHub账号
    echo.
    echo 详细步骤请查看 DEPLOY.md
    pause
    exit /b 1
)

echo.
echo ============================================
echo    ✅ 发布成功！
echo ============================================
echo.
echo 项目地址: https://github.com/ifyou1434358471-bot/paper-citation-assistant
echo.
pause
