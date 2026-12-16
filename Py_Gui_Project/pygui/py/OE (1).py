#OE.py
# Order Entry window, paired with basic program OE.BP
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

# 
# rem the sd module is an extension module defined in sdext_py.c created by the sd VM using the python c api 
#   
import sd



SDME_FM  = chr(254)
SDME_VM  = chr(253)
SDME_SVM = chr(252)

_gui_closed = False
_close_event_sent = False
values = {} 


# need this known global object to load dropdown lists
MY_CM_LIST = []

sg.theme('SystemDefault')

# --- Layout Sections ---
  Frame1_layout = [
  [sg.Text(text='Customer Id',size=(11,1)),sg.Combo("", key='CM_LIST', size=(11,1), readonly=True), sg.Button(button_text='Get',size=(5,1))],
  [sg.Button(button_text='New',size=(5,1))],
  [sg.Text(text='Name',size=(9,1)),sg.Input(size=(29,1),key='CM_NAME', readonly=True)],
  [sg.Text(text='Addr1',size=(9,1)),sg.Input(size=(29,1),key='CM_ADDR', readonly=True)],
  [sg.Text(text='Addr2',size=(9,1)),sg.Input(size=(29,1),key='CM_ADDR2', readonly=True)],
  [sg.Text(text='City, St.',size=(9,1)),sg.Input(size=(21,1),key='CM_CITY', readonly=True),sg.Input(size=(8,1),key='CM_STATE', readonly=True)],
  [sg.Text(text='Zip, Co',size=(9,1)),sg.Input(size=(13,1),key='CM_ZIP', readonly=True),sg.Input(size=(16,1),key='CM_COUNTRY', readonly=True)],
  [sg.Text(text='AR Limit',size=(9,1)),sg.Input(size=(11,1),key='CM_AR_LIMIT'),sg.Text(text='Terms',size=(5,1)),sg.Combo(size=(11,1),key='CM_TERMS',values=CM_TERMS_LIST)],
  [sg.Text(text='Phone',size=(9,1)),sg.Input(size=(12,1),key='CM_PHONE'),sg.Text(text='Fax',size=(5,1)),sg.Input(size=(12,1),key='CM_FAX')],
  [sg.Text(text='Web Site',size=(8,1)),sg.Input(size=(19,1),key='CM_WEB'),sg.Text(text='Status',size=(6,1)),sg.Combo(size=(11,1),key='CM_STATUS',values=CM_STAT_LIST)],
  [sg.Text(text='Rep',size=(8,1)),sg.Input(size=(19,1),key='CM_REP'),sg.Text(text='ShipTo',size=(6,1)),sg.Input(size=(11,1), key = 'CM_DFLT_SHIP_ID', readonly=True) ]
  
  ] 
  
  frmShipTo_layout = [
  [sg.Text(text='Ship To Id',size=(11,1)),sg.Combo("", key='CS_LIST', size=(11,1)), sg.Button(button_text='Get ShipTo',size=(10,1), disabled=True)],
  [sg.Button(button_text='Save As New',size=(11,1), disabled=True)],
  [sg.Text(text='Name',size=(5,1)),sg.Input(size=(30,1),key='CS_NAME')],
  [sg.Text(text='Addr1',size=(5,1)),sg.Input(size=(30,1),key='CS_ADDR')],
  [sg.Text(text='Addr2',size=(5,1)),sg.Input(size=(30,1),key='CS_ADDR2')],
  [sg.Text(text='City, St.',size=(9,1)),sg.Input(size=(21,1),key='CS_CITY'),sg.Combo(size=(8,1),key='CS_STATE',values=STATES_LIST)],
  [sg.Text(text='Zip, Co',size=(9,1)),sg.Input(size=(12,1),key='CS_ZIP'),sg.Input(size=(15,1),key='CS_COUNTRY')],
  [sg.Text(text='Phone',size=(9,1)),sg.Input(size=(12,1),key='CS_PHONE'),sg.Text(text='Fax',size=(3,1)),sg.Input(size=(12,1),key='CS_FAX')],
  [sg.Text(text='Status',size=(5,1)),sg.Combo(size=(11,1),key='CS_STATUS',values=CS_STAT_LIST)],
  [sg.Button(button_text='Set As Default',size=(12,2))]
  ]
  

  
  col1 = sg.Column([
  [sg.Table(headings=['Customer Name', 'Contact Phone', 'Contact Email'],values=CUST_CONTACTS,num_rows=6,key='CM_CONTACT',alternating_row_color="light steel blue",auto_size_columns=False,col_widths=[25, 15, 30],enable_events=True, justification='left', select_mode=sg.TABLE_SELECT_MODE_BROWSE,font=("Consolas", 11))],

  [sg.Input(size=(32,1),key="CC_NAME",font=("Consolas", 11),pad=0),sg.Input(size=(18,1),key="CC_PHONE",font=("Consolas", 11),pad=0),sg.Input(size=(37,1),key="CC_EMAIL",font=("Consolas", 11),pad=0)]
  ])
customer_frame = [
    [sg.Text('Customer:', size=(10, 1)), 
     sg.Combo(CUSTOMERS, key='OE_CM_ID', size=(30, 1), readonly=True), sg.Text('PO:',size=(3,1)),sg.Input(key='OE_PO',size=(15,1))],
    [sg.Text('Order Date:', size=(10, 1)), 
     sg.Input(key='OE_DATE', size=(15, 1), default_text='2026-11-20'),
     sg.CalendarButton('Select Date', target='OE_DATE', format='%Y-%m-%d')]
]

item_entry_frame = [
    [sg.Text('Product:', size=(8, 1)), 
     sg.Combo(list(ITEMS.keys()), key='OE_PD_ID', size=(20, 1), enable_events=True, readonly=True),
     sg.Text('Name:', size=(5, 1)),sg.Input(key='OE_NAME',size=(30,1),readonly=True)],
     [sg.Text('Desc:', size=(8, 1)),sg.Input(key='OE_DESC',size=(45,1),readonly=True),sg.Text('Rev:', size=(4, 1)),sg.Input(key='OE_REV',size=(5,1),readonly=True),sg.Text('Price: $', size=(6, 1)), 
     sg.Text('0.00', key='OE_UNIT_PRC', size=(8, 1))],
    [sg.Text('Quantity:', size=(8, 1)), 
     sg.Input('1', key='OE_QTY', size=(8, 1)),sg.Text('Due Date:', size=(9, 1)), 
     sg.Input(key='OE_DUEDATE', size=(15, 1), default_text='2026-11-20'),
     sg.CalendarButton('Select Date', target='OE_DUEDATE', format='%Y-%m-%d')],
     [sg.Button('Add Item', key='-ADD_ITEM-', bind_return_key=True)]
]

# Table setup
headings = ['Product','Qty',  'Unit Price', 'Due Date', 'Subtotal']
order_rows = []

layout = [
    [sg.Text('Order Entry Form', font=('Any', 16, 'bold'))],
    [sg.Frame('Customer Information', customer_frame, expand_x=True)],
    [sg.Frame('Add Line Item', item_entry_frame, expand_x=True)],
    [sg.Table(values=order_rows, headings=headings, key='-TABLE-',
              auto_size_columns=False, col_widths=[20, 6, 10, 15, 12],
              justification='right', num_rows=8, expand_x=True, enable_events=True)],
    [sg.Button('Remove Selected', key='-REMOVE-'),
     sg.Push(),
     sg.Text('Order Total: $', font=('Any', 12, 'bold')),
     sg.Text('0.00', key='-TOTAL-', font=('Any', 12, 'bold'), size=(10, 1))],
    [sg.HorizontalSeparator()],
    [sg.Push(), sg.Button('Clear Form', key='-CLEAR-'), sg.Button('Submit Order', key='-SUBMIT-', button_color=('white', 'green'))]
]

window = sg.Window('Order Entry System', layout, finalize=True)

def update_total():
    total = sum(float(row[4]) for row in order_rows)
    window['-TOTAL-'].update(f'{total:.2f}')

# --- Event Loop ---
while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED:
        break

    # Update unit price display when product changes
    elif event == 'OE_PD_ID':
        selected_item = values['OE_PD_ID']
        price = ITEMS.get(selected_item, 0.0)
        window['OE_UNIT_PRC'].update(f'{price:.2f}')

    # Add item to the order table
    elif event == '-ADD_ITEM-':
        item = values['OE_PD_ID']
        if not item:
            sg.popup_error('Please select a Product.')
            continue
        try:
            qty = int(values['OE_QTY'])
            if qty <= 0:
                raise ValueError
        except ValueError:
            sg.popup_error('Quantity must be a positive whole number.')
            continue

        unit_price = ITEMS[item]
        subtotal = qty * unit_price
        due = values['OE_DUEDATE']
        order_rows.append([item, qty, f'{unit_price:.2f}', due, f'{subtotal:.2f}'])
        
        window['-TABLE-'].update(values=order_rows)
        window['OE_QTY'].update('1')
        update_total()

    # Remove selected row from table
    elif event == '-REMOVE-':
        selected_indices = values['-TABLE-']
        if selected_indices:
            # Delete in reverse order so indices don't shift
            for index in sorted(selected_indices, reverse=True):
                del order_rows[index]
            window['-TABLE-'].update(values=order_rows)
            update_total()

    # Reset the entire form
    elif event == '-CLEAR-':
        order_rows.clear()
        window['-TABLE-'].update(values=order_rows)
        window['OE_CM_ID'].update('')
        window['OE_PO'].update('')
        window['OE_PD_ID'].update('')
        window['OE_UNIT_PRC'].update('0.00')
        window['OE_QTY'].update('1')
        update_total()

    # Submit order payload
    elif event == '-SUBMIT-':
        if not values['OE_CM_ID']:
            sg.popup_error('Please select a customer before submitting.')
            continue
        if not order_rows:
            sg.popup_error('Cannot submit an empty order.')
            continue

        order_data = {
            'customer': values['OE_CM_ID'],
            'date': values['OE_DATE'],
            'items': order_rows,
            'total': window['-TOTAL-'].get()
        }
        
        # Replace this print/popup with your database or CSV save logic
        print('Submitted Order:', order_data)
        sg.popup('Order Submitted!', f"Customer: {order_data['customer']}\nTotal: ${order_data['total']}")
        window.write_event_value('-CLEAR-', None)

window.close()