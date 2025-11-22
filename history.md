
# History

## 2015/05/23
Added status bar

## 2015/05/23
Added right-click menu

## 2015/05/18
Changed to python3

## 2015/05/13
Made it possible to change config via arguments

## 2015/05/12
Hotkey with Alt + F12. Bring to front

## 2015/05/06
Judge whether to use migemo or not by INI

## 2015/05/05
Show error with MessageBox if ini file does not exist

## 2015/05/05
Added style=wx.LB_SORT to wx.ListBox for sorting

## 2015/05/04
Japanese support. After much research, just setting INI to UTF-8 worked

## 2015/05/03
Migemo support

## 2015/05/02
Changed ini file handling from ConfigParser to configobj  
Because Katakana could not be read

## 2015/05/02
Modified to start at center of screen

## 2015/05/02
Set icon at top left after starting exe

## 2015/05/01
Focus on TxtCtr and initialize with Escape

## 2015/05/01
App launches with mouse double-click

## 2015/05/01
Show title in window

## 2015/04/30
Initialize TxtCtr and ListBox after app launch

## 2015/04/30
Changed so app does not exit after launch

## 2015/04/29
Merged TextCtrl and ListBox from separate frames into one frame

## 2015/04/29
Changed app list to INI format so variables and comments can be used

## 2015/04/29
Do not pop up errors
Changed py2exe settings
http://techkr.blogspot.jp/2010/08/py2xe-how-to-hide-your-gui-application.html

## 2015/04/29
Changed so maximize button etc. are not shown
```
Frm = wx.Frame(None, -1, "cmdLauncher", size=(400,50),pos=(400,400))
Frm = wx.Frame(None, -1, "cmdLauncher", size=(400,50),pos=(400,400), style=wx.CAPTION)
```

### 2015/04/29
Changed so only one is shown in taskbar (was showing two)
```
Before: self.lbFrame = wx.Frame(None, 0, "wxPython", size=(400,200),pos=(400,460),style=wx.DOUBLE_BORDER)
After: self.lbFrame = wx.Frame(None, 0, "wxPython", size=(400,200),pos=(400,460),style=wx.FRAME_NO_TASKBAR)
```

### 2015/04/29
```
Changed class CmdLauncher(wx.PySimpleApp): to class CmdLauncher(wx.App):
app = CmdLauncher(False)
```
No error when exiting with Escape after running exe made by py2exe

wxPython code style guide
http://d.hatena.ne.jp/Megumi221/20120120/1327035533

wx.App() can do the same as wx.PySimpleApp(), so wx.PySimpleApp() is not needed  
Exception: On MacOS, when using wx.App(), the traceback screen disappears instantly on error. With wx.PySimpleApp(), it is shown in standard output


### 2015/04/26
Removed case sensitivity when entering
```
 get_word = self.TxtCtr.GetValue()  to  get_word = self.TxtCtr.GetValue().lower()
 Changed "if word in line:" to "if word in line.lower():"
```

### 2015/04/26
Modified so app list is OK even with line breaks
```
if x != '\n':
```


# Plans
### Show error if executable does not exist

### Change screen size with ini