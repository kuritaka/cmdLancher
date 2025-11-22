rem ==================================================================
rem This is a batch file for creating cmdLauncher.exe from cmdLauncher.py.
rem ==================================================================

pause

rem clean up(remove directorys)
rd build /s /q
rd dist /s /q
pause

C:\Python34\python.exe setup.py py2exe

copy config_sample.ini dist\config.ini
copy config_sample.ini dist\config_sample.ini
copy config_sample_japanese.ini dist\config_sample_japanese.ini
copy L.ico dist
copy migemo.dll dist

rem document
copy start_sample_ini.bat dist
copy start_sample_ini_japanese.bat dist
copy README_Japanese.txt dist
copy README_English.txt dist


rem The dictionary has a license, so please copy it separately.
mkdir dist\Dict
rem copy Dict dist\Dict

pause