# MENU.py
# App Menu window, paired with basic program MENU.BP
# intent is to create a fully (or somewhat fully) functional app to demo (read test) PyGui integration
# Notes:
# All imports happen within the _setup.py script
# We should define windows within a function to ensure objects used during creation (the layout) get garbage collected.
# Because we are running embedded within the sd app and it is possible the sd process could be alive for long periods of
#  time, we should clean up (set to None) any objects created either within the _setup.py or _step.py script.
# Also at some point the sd Python function PY_PYGUISTEP()  (sd_py_gui_step in sdext_py.c) should be passed the name of #  the function defined in the _step.py script (in this example gui_step).  Currently it is hardcoded.
#**************************************************************************
# This is free and unencumbered software released into the public domain.
#
# Anyone is free to copy, modify, publish, use, compile, sell, or
# distribute this software, either in source code form or as a compiled
# binary, for any purpose, commercial or non-commercial, and by any
# means.
#
# In jurisdictions that recognize copyright laws, the author or authors
# of this software dedicate any and all copyright interest in the
# software to the public domain. We make this dedication for the benefit
# of the public at large and to the detriment of our heirs and
# successors. We intend this dedication to be an overt act of
# relinquishment in perpetuity of all present and future rights to this
# software under copyright law.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
# IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR
# OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
# ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
# OTHER DEALINGS IN THE SOFTWARE.
#
# For more information, please refer to <https://unlicense.org>
#*************************************************************************


import FreeSimpleGUI as sg
# rem the sd module is an extension module defined in sdext_py.c created by the sd VM using the python c api 
#   
import sd

_gui_closed = False
_close_event_sent = False
values = {} 

def menu_bar():

    sg.set_options(element_padding=(0, 0))

    # ------ Menu Definition ------ #
    menu_apps = [['&Apps',['&Customers','&Products','&Orders']],
                ['&Toolbar', ['---', 'Command1', 'Command2',
                              '---', 'Command3', 'Command4']],
                ['&Help', '&About']
                ]

    menu_layout = [
        [sg.Menu(menu_apps, tearoff=False, pad=(200, 1))]
    ]

    return sg.Window('Apps', menu_layout, default_button_element_size=(12, 1),size=(500,1), resizable=True, finalize=True)

 
#
# define the all important step function
# this is called by the VM basic program with the function PY_PYGUISTEP()
# Note the py function name "gui_step" is hardcoded into the c function sd_py_gui_step defined in sdext_py.c
#   at some point we should make the function name a parameter, but not today......
def gui_step(max_milliseconds=5):
  # note we must declare as global otherwise our sd functions will not find in global dict 
  global _gui_closed, _close_event_sent, values  
  

  if _gui_closed:
    return 0

  if not main_window.TKroot.winfo_exists():
    _gui_closed = True
    return 0

  event, values = main_window.read(timeout=max_milliseconds)
  
  if event == '__TIMEOUT__':
  # in an actual app we would not pass this event, 
  #    unless you want to see the timeout returns to VM
  #    sd.post_event(event, event)
    pass
  
  # closing window logic
  elif event in (sg.WIN_CLOSED, 'Exit'):
    main_window.close()
    _gui_closed = True
    _close_event_sent = True
    # tell the VM we are done
    sd.post_event("main_window", "closed")
    return 0
        
  elif event == 'Customers':
    # check with we need to warn user
    payload = "Customers Menu Button Clicked"
    sd.post_event("CUSTOMERS",payload)
    # #
  elif event == 'About':
    payload = "About Menu Button Clicked"
    sd.post_event(event,payload)
  # #
        
  return 0    
    
    
sg.set_options(font=("Helvetica", 11))
main_window = menu_bar()
#
# rem print(window.key_dict.keys()) to list keys in window
# dict_keys(['-UNAME-', '-DOB-', '-ACCOUNT-', 'Ok'])
# • Replace all text: Pass a new string into the update() method to clear the old content and show the new text.
# • Append new text: Use window["key"].update("additional text", append=True) to add new lines to the bottom without deleting # existing text.

main_window.TKroot.update_idletasks()
main_window.TKroot.update()