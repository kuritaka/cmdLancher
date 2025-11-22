# cmdLancher


## What is cmdLancher?
cmdLauncher is a useful launcher for Microsoft Windows.  
You can easily access the software, file, folder you registerd.


### Technology used
  * Python
  * wxPython
  * py2exe
  * Python Win32 Extensions
  * ConfigObject
  * python-cmigemo


## Download windows exe file
https://github.com/kuritaka/cmdLancher/releases


## Screenshots
<img src="screenshots/cmdlauncher.png" alt="cmdLancher" width="400">


## Hotkeys

| Hotkeys      | Operation                                                        |
|--------------|-------------------------------------------------------------------|
| Esc          | Initialize cmdLauncher and focus the input area.                  |
| Enter        | Launch the software                                              |
| Up / Down    | Select the software                                              |
| Alt + F4     | Exit                                                             |
| Alt + F12    | Display cmdLauncher in the foreground                            |


## Configuration
Edit config.ini  
Please use config_sample.ini as a reference.  
If you dobule click a start_sample_ini.bat, you can use config_sample.ini.

### comment
```
# comment
```


### Variable
%(NAME)s
```
 [software] 
firefox = C:\Program Files (x86)\Mozilla Firefox\firefox.exe
Web firefox (Gmail) = %(firefox)s https://mail.google.com/
```

### Sample Configuration


#### Windows
```
#Windows
Windows : Startup = explorer.exe shell:Startup
Windows : Quick Launch = explorer.exe shell:Quick Launch
Windows : SendTo = explorer.exe shell:shell:SendTo
Windows : Resource Monitor (resmon) = resmon
Windows : Task Manager (taskmgr) = taskmgr
Windows : Network Connections(ncpa.cpl) = control.exe ncpa.cpl 
Windows : NetworkAndSharingCenter = control.exe /name Microsoft.NetworkAndSharingCenter
Windows : Services = explorer.exe C:\windows\system32\services.msc
Windows : Shared Folders/MMC = explorer.exe C:\windows\system32\fsmgmt.msc
Windows : Administrative Tools = control.exe admintools
Windows : Add/Remove Programs = control.exe appwiz.cpl
```


#### Browser
```
#Browser
IE = C:\Program Files\Internet Explorer\iexplore.exe
firefox = C:\Program Files (x86)\Mozilla Firefox\firefox.exe
chrome = C:\Users\XXXXX\AppData\Local\Google\Chrome\Application\chrome.exe
Opera = C:\Program Files (x86)\Opera\launcher.exe
Vivaldi = C:\Users\XXXXX\AppData\Local\Vivaldi\Application\vivaldi.exe

#Bookmark
Web firefox (Gmail) = %(firefox)s https://mail.google.com/
Web chrome (Gmail)  = %(chrome)s https://mail.google.com/
Web chrome (facebook)  = %(chrome)s https://www.facebook.com/
```


#### Explorer
```
Explorer (for hosts) = explorer C:\Windows\System32\drivers\etc
Explorer \\192.168.0.1\test1 = explorer \\192.168.0.1\test1
Explorer \\192.168.0.1\test2 = explorer \\192.168.0.1\test2
```

#### Editor
```
notepad : etc\hosts = notepad C:\Windows\System32\drivers\etc\hosts
```

#### MS Office
```
#MS Office
MS Office winword = C:\Program Files (x86)\Microsoft Office\Office12\WINWORD.EXE
MS Office excel = C:\Program Files (x86)\Microsoft Office\Office12\EXCEL.EXE
MS Office powerpnt = C:\Program Files (x86)\Microsoft Office\Office12\POWERPNT.EXE
MS Office visio  = C:\Program Files (x86)\Microsoft Office\Office12\VISIO.EXE
MS Office onenote = C:\Program Files (x86)\Microsoft Office\Office12\ONENOTE.EXE
```

#### putty
```
putty = C:\putty\putty.exe

putty (192.168.0.10)  = %(putty)s -ssh -pw PASSWORD USER01@192.168.0.10
putty (192.168.0.11)  = %(putty)s -ssh USER01@192.168.0.11:10022
putty (192.168.0.12)  = %(putty)s 192.168.0.12 -l USER01 -i C:\putty\keys\id_rsa

putty (192.168.0.100)  = %(putty)s -telnet 192.168.0.100:22
putty (192.168.0.101)  = %(putty)s  telnet://192.168.0.101/

putty (session name) = %(putty)s -load "session name"
```

#### teraterm
```
#teraterm
teraterm = C:\Program Files (x86)\teraterm\ttermpro.exe

#Password Authentication
teraterm (192.168.0.9) = %(teraterm)s /KR=UTF8 /KT=UTF8 192.168.0.9:22 /ssh /2 /auth=password /user=user01 /passwd=pass01
teraterm (192.168.0.10) = %(teraterm)s /KR=EUC /KT=EUC 192.168.0.10:22 /ssh /2 /auth=password /user=user01 /passwd=pass01

#Key Authentication
teraterm (192.168.0.11) = %(teraterm)s 192.168.0.11:22 /ssh /2 /auth=publickey /user=user01 /passwd=aaa /keyfile=c:\tmp\id_rsa

#Port Forwading (/ssh- Local Port : remote Server IP : Remote Port)
teraterm (192.168.0.11) = %(teraterm)s 192.168.0.11:22 /ssh /2 /auth=publickey /user=user01 /passwd=aaa /keyfile=c:\tmp\id_rsa /ssh-L443:xx.xx.xx.xx:443


#Pagent Authentication
teraterm (192.168.0.12) = %(teraterm)s 192.168.0.12:22 /ssh /2 /auth=pageant /user=user01

#Challenge Authentication
teraterm (192.168.0.13) = %(teraterm)s 192.168.0.13:22 /ssh /2 /auth=challenge /user=user01 /passwd=aaa
```


#### FileZilla Client
```
FileZilla = C:\Program Files\FileZilla FTP Client\filezilla.exe

#Password Authentication
FileZilla (192.168.0.10) = %(FileZilla)s sftp://user:pass@host:port/path
FileZilla (192.168.0.11) = %(FileZilla)s sftp://user:pass@192.168.0.11:22/tmp
FileZilla (192.168.0.11) = %(FileZilla)s sftp://username:password@ftp.server2.com --local="C:\server2 downloads"

#Private Key Authentication
# Import the private key in advance 
FileZilla (192.168.0.11) = %(FileZilla)s sftp://user@192.168.0.11:22/tmp
```

#### WinSCP
```
#WinSCP
WinSCP = C:\Program Files (x86)\WinSCP\WinSCP.exe

#Password Authentication
WinSCP (user01@192.168.0.10) = %(WinSCP)s user01:pass01@192.168.0.10

#Key Authentication
WinSCP (user01@192.168.0.10) = %(WinSCP)s /privatekey=C:\ssh_key\user01.nopass.ppk user01:@192.168.0.10
WinSCP (user01@192.168.0.10:1022) = %(WinSCP)s /privatekey=C:\ssh_key\user01.nopass.ppk user01:@192.168.0.10:1022
```


#### Remote Desktop(mstsc)
```
#mstsc
RemoteDesktop(mstsc) = mstsc
RemoteDesktop(mstsc) fullscreen = mstsc  /f
RemoteDesktop(mstsc) /w:1600 /h:1200 = mstsc  /w:1600 /h:1200
RemoteDesktop(mstsc) /w:1440 /h:1050 = mstsc  /w:1440 /h:1050
RemoteDesktop(mstsc) /w:1440 /h:900 = mstsc  /w:1440 /h:900
RemoteDesktop(mstsc) /w:1280 /h:1024 = mstsc  /w:1280 /h:1024

RemoteDesktop(mstsc) 192.168.0.10 = mstsc /v:192.168.0.10
RemoteDesktop(mstsc) 192.168.0.10 fullscreen = mstsc /v:192.168.0.10 /f
RemoteDesktop(mstsc) 192.168.0.10 /w:1600 /h:1200 = mstsc /v:192.168.0.10 /w:1600 /h:1200
```
