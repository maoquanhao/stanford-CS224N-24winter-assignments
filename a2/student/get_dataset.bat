@echo off
setlocal enabledelayedexpansion

set DATASETS_DIR=utils\datasets
mkdir %DATASETS_DIR% 2>nul

cd %DATASETS_DIR%

:: Get Stanford Sentiment Treebank
where wget >nul 2>nul
if %errorlevel% equ 0 (
  wget http://nlp.stanford.edu/~socherr/stanfordSentimentTreebank.zip
) else (
  powershell -Command "Invoke-WebRequest -Uri http://nlp.stanford.edu/~socherr/stanfordSentimentTreebank.zip -OutFile stanfordSentimentTreebank.zip"
)

:: 使用 PowerShell 解压
powershell -Command "Expand-Archive -Path stanfordSentimentTreebank.zip -DestinationPath . -Force"

del stanfordSentimentTreebank.zip

endlocal