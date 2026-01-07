@echo off
REM Windows批处理版本的 pre-commit hook
REM 自动调用 Python 脚本

python "%~dp0pre-commit" %*
exit /b %ERRORLEVEL%
