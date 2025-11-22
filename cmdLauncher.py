# -*- coding: UTF-8 -*-
import wx,subprocess,sys,cmigemo,re,win32con,win32gui,win32api
from configobj import ConfigObj, ConfigObjError

sys.stderr = sys.stdout

migemo_object = None

#============================================================
#INI
#============================================================
param = sys.argv
argc = len(param)

if argc == 1:
    print ("ini file is config.ini")
    myini = "config.ini"
else:
    print ("ini file is" +  param[1])
    myini = param[1]


#inifile = ConfigObj(myini)
try:
    inifile = ConfigObj(myini, encoding='UTF8', file_error=True)
except (ConfigObjError, IOError) as e:
    message = "ini file error. cmdLauncher cann't find ini file or ini file is wrong."
    self.show_error(message)
    #print 'Could not read "%s": %s' % (myini, e)

#Default
default_values = { 'config': {'migemo' : 'no',
                              'mod' : 'ALT',
                              'vk' : 'F12'
                              }
                  }

user_values = ConfigObj(myini, encoding='UTF8', file_error=True)
inifile = ConfigObj(default_values)
inifile.merge(user_values)

#print inifile['config']['migemo']


#Global hotkey
global vk, modifiers
mod = inifile['config']['mod']
vk = inifile['config']['vk']

#print vk
#print modifiers

if vk == "ALT":
    modifiers = win32con.MOD_ALT
elif vk == "CONTROL":
    modifiers = win32con.MOD_CONTROL
elif vk == "SHIFT":
    modifiers = win32con.MOD_SHIFT
elif vk == "WIN":
    modifiers = win32con.MOD_WIN
else:
    modifiers = win32con.MOD_ALT

if vk == "F12":
    vk = win32con.VK_F12
elif vk == "F11":
    vk = win32con.VK_F11
else:
    vk = win32con.VK_F12




#============================================================
class IncrementalSearch:
    def __init__(self,pattern,list):
        self.pattern = pattern
        self.new_list = []
        self.old_list = list

    def GetBackList(self):
        global migemo_object

        if migemo_object==None:
            migemo_object = cmigemo.Migemo('Dict\migemo-dict')
        re_pattern = migemo_object.query(self.pattern)
        try:
            migemo_re_object = re.compile(re_pattern, re.IGNORECASE)
        except re.error:
            return False

        for x in self.old_list:
            if migemo_re_object.search(x):
                self.new_list.append(x)
        return self.new_list



class MyTxtFrm(wx.Frame):
    def __init__(self, parent, id, title):
        wx.Frame.__init__(self, parent, id, title)

        icon = wx.Icon('./L.ico',wx.BITMAP_TYPE_ICO)
        self.SetIcon(icon)


        self.Centre()
        self.regHotKey(modifiers, vk)
        self.Bind(wx.EVT_HOTKEY, self.handleHotKey, id=self.hotKeyId)
        #self.Bind(wx.EVT_HOTKEY, self.bringToFront('cmdLauncher'), id=self.hotKeyId)


        self.Dict = {}
        for option in inifile['software']:
            #print option
            key = option
            path = inifile['software'][option]
            self.Dict[key] = path    #Change the value of a dictionary object: dictionary_object[key] = object

        #print self.Dict.keys()
        #for line in self.Dict:
            #print line
        #List = self.Dict.keys()
        #print (List)

        self.List = list()
        for i in self.Dict.keys():
            self.List.append(i)

        self.TxtCtr = wx.TextCtrl(self, -1)
        self.LBox = wx.ListBox(self, -1, choices = self.List, style=wx.LB_SORT)   #Set what to display in the ListBox
        #The list of keys of a dictionary object is dictionary_object.keys()

        self.TxtCtr.Bind(wx.EVT_KEY_DOWN, self.OnKeyDown)
        self.TxtCtr.Bind(wx.EVT_TEXT,self.OnText)

        self.LBox.Bind(wx.EVT_RIGHT_UP, self.OnRightUp)
        #self.LBox.Bind(wx.EVT_LEFT_DCLICK, self.OnMouseLeftDClick)
        self.LBox.Bind(wx.EVT_LISTBOX_DCLICK, self.OnMouseLeftDClick)
        self.LBox.Bind(wx.EVT_LISTBOX, self.SetStatus)
        self.LBox.Bind(wx.EVT_KEY_DOWN, self.OnKeyDown)


        self.sizer = wx.BoxSizer(wx.VERTICAL)
        self.sizer.Add(self.TxtCtr, 0, wx.EXPAND)
        self.sizer.Add(self.LBox, 1, wx.EXPAND)
        self.SetSizer(self.sizer)
        self.SetAutoLayout(1)
        self.sizer.Fit(self)

    def SetStatus(self, event):
        #Status
        cmd_name = self.LBox.GetStringSelection()
        path_file = self.Dict[cmd_name]
        self.SetStatusText(path_file)

    def show_error(self,message):
        #message = "cann't find ini file"
        dialog = wx.MessageDialog(None, message, 'Error!', wx.OK|wx.ICON_ERROR)
        dialog.ShowModal()
        wx.Exit()


    def OnRightUp(self, event):
        print ("RightUp")
        if not hasattr(self, "popupID1"): # Define only once after startup
            self.popupID1 = wx.NewId()
            self.popupID2 = wx.NewId()

            self.Bind(wx.EVT_MENU, self.OnMouseLeftDClick, id=self.popupID1)
            self.Bind(wx.EVT_MENU, self.CopyPathClipboard, id=self.popupID2)


        menu = wx.Menu()
        menu.Append(self.popupID1, "Open")
        menu.Append(self.popupID2, "Copy Path to Clipboard")

        self.PopupMenu(menu)
        menu.Destroy()

    def CopyPathClipboard(self, event):
            cmd_name = self.LBox.GetStringSelection()
            path_file = self.Dict[cmd_name]
            print (path_file)

            #Clipboard
            c_board = wx.Clipboard()
            c_board.SetData(wx.TextDataObject(path_file))
            c_board.Flush()
            c_board.Close()

            #Initialization
            self.TxtCtr.SetFocus()
            self.TxtCtr.ChangeValue("")
            self.LBox.Set(self.List)
            return

    def OnMouseLeftDClick(self, event):
            cmd_name = self.LBox.GetStringSelection()
            path_file = self.Dict[cmd_name]
            print (path_file)
            subprocess.Popen(path_file)
            #Initialization
            self.TxtCtr.SetFocus()
            self.TxtCtr.ChangeValue("")
            self.LBox.Set(self.List)
            return

    def OnKeyDown(self,event):
        key = event.GetKeyCode()
        if key ==  wx.WXK_ESCAPE:
            #Initialization
            self.TxtCtr.ChangeValue("")
            self.LBox.Set(self.List)
            self.TxtCtr.SetFocus()
        elif key == wx.WXK_UP:
            count = self.LBox.GetCount()
            next = self.LBox.GetSelection() - 1
            if next >=  0:
                self.LBox.SetSelection(next)
            else: self.LBox.SetSelection(count - 1)
            #Status
            cmd_name = self.LBox.GetStringSelection()
            path_file = self.Dict[cmd_name]
            self.SetStatusText(path_file)

        elif key == wx.WXK_DOWN:
            count = self.LBox.GetCount()
            next = self.LBox.GetSelection() + 1
            if next < count:
                self.LBox.SetSelection(next)
            else: self.LBox.SetSelection(0)
            #Status
            cmd_name = self.LBox.GetStringSelection()
            path_file = self.Dict[cmd_name]
            self.SetStatusText(path_file)

        elif key in (wx.WXK_RETURN, wx.WXK_NUMPAD_ENTER):
            cmd_name = self.LBox.GetStringSelection()
            path_file = self.Dict[cmd_name]
            print (path_file)
            subprocess.Popen(path_file)
            #Initialization
            self.TxtCtr.ChangeValue("")
            self.LBox.Set(self.List)
            return
        else: event.Skip()



    if inifile['config']['migemo'] == 'yes':
        # Use migemo
        def OnText(self,event):

            print ("migemo")
            word = self.TxtCtr.GetValue()
            print (word)
            isearch = IncrementalSearch(word,self.List)
            try:
                new_list = isearch.GetBackList()
            except:
                return False
            if new_list:
                self.LBox.Set(new_list)
                self.LBox.SetSelection(0)
                #self.ShowToolTip()
            else: event.Skip()
            event.Skip()

    else:
        # Do not use migemo
        def OnText(self,event):
            print ("nomigemo")
            get_word = self.TxtCtr.GetValue().lower()
            #get_word = self.TxtCtr.GetValue()
            #print get_word
            try:
                get_list = self.SearchWord(get_word)
            except:
                return False
            self.LBox.Set(get_list)
            self.LBox.SetSelection(0)
            event.Skip()


    def SearchWord(self,word):
        new_list = []
        #for line in self.List:
            #print line
        for line in self.List:   #important
            #print line
            if word in line.lower():
            #if word in line:
                #print line
                new_list.append(line)
        return new_list


    #Hotkey
    def regHotKey(self, modifiers, ghkvk):
        """
        This function registers the hotkey Alt+F12 with id=150
        """
        print (modifiers)
        print (ghkvk)
        self.hotKeyId = 150
        #self.RegisterHotKey(self.hotKeyId,win32con.MOD_ALT, win32con.VK_F12) #the key to watch for
        self.RegisterHotKey(self.hotKeyId, modifiers, ghkvk) #the key to watch for


    def handleHotKey(self, evt):
        print ('clicks on')
        self.bringToFront('cmdLauncher')
        self.TxtCtr.SetFocus()
        self.TxtCtr.ChangeValue("")
        self.LBox.Set(self.List)




    #Bring to front
    def windowEnumerationHandler(self, hwnd, resultList):
        '''
        This is a handler to be passed to win32gui.EnumWindows() to generate
        a list of (window handle, window text) tuples.
        '''

        resultList.append((hwnd, win32gui.GetWindowText(hwnd)))

    def bringToFront(self, windowText):
        '''
        Method to look for an open window that has a title that
        matches the passed in text. If found, it will proceed to
        attempt to make that window the Foreground Window.
        '''
        secondsPassed = 0
        while secondsPassed <= 5:
            # sleep one second to give the window time to appear
            #wx.Sleep(1)

            print ('bringing to front')
            topWindows = []
            # pass in an empty list to be filled
            # somehow this call returns the list with the same variable name
            win32gui.EnumWindows(self.windowEnumerationHandler, topWindows)
            print (len(topWindows))
            # loop through windows and find the one we want
            for i in topWindows:
                if windowText in i[1]:
                    print (i[1])
                    win32gui.ShowWindow(i[0],5)
                    win32gui.SetForegroundWindow(i[0])
            # loop for 5-10 seconds, then break or raise
            handle = win32gui.GetForegroundWindow()
            if windowText in win32gui.GetWindowText(handle):
                break
            else:
                # increment counter and loop again
                secondsPassed += 1



class MyApp(wx.App):
    def OnInit(self):
        self.TxtFrm = MyTxtFrm(None, -1, 'cmdLauncher')
        self.TxtFrm.SetSize( (500, 500) )
        self.TxtFrm.CreateStatusBar()
        self.TxtFrm.Show()
        self.TxtFrm.TxtCtr.SetFocus()
        return 1




app = MyApp()
app.MainLoop()
