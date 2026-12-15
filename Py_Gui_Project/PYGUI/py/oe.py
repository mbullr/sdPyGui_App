import FreeSimpleGUI as sg

# Sample data (can be loaded from your CSV or database)
CUSTOMERS = ['Acme Corp', 'Globex Inc', 'Soylent Corp', 'Initech']
ITEMS = {
    'Widget A': 19.99,
    'Gadget B': 45.50,
    'Doohickey C': 9.25,
    'Thingamajig D': 120.00
}

sg.theme('SystemDefault')

# --- Layout Sections ---
customer_frame = [
    [sg.Text('Customer:', size=(10, 1)), 
     sg.Combo(CUSTOMERS, key='OE_CM_ID', size=(30, 1), readonly=True)],
    [sg.Text('Order Date:', size=(10, 1)), 
     sg.Input(key='OE_DATE', size=(15, 1), default_text='2026-11-20'),
     sg.CalendarButton('Select Date', target='OE_DATE', format='%Y-%m-%d')]
]

item_entry_frame = [
    [sg.Text('Item:', size=(8, 1)), 
     sg.Combo(list(ITEMS.keys()), key='OE_IT_ID', size=(20, 1), enable_events=True, readonly=True),
     sg.Text('Price: $', size=(6, 1)), 
     sg.Text('0.00', key='OE_UNIT_PRC', size=(8, 1))],
    [sg.Text('Quantity:', size=(8, 1)), 
     sg.Input('1', key='OE_QTY', size=(8, 1)),sg.Text('Due Date:', size=(10, 1)), 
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
    elif event == 'OE_IT_ID':
        selected_item = values['OE_IT_ID']
        price = ITEMS.get(selected_item, 0.0)
        window['OE_UNIT_PRC'].update(f'{price:.2f}')

    # Add item to the order table
    elif event == '-ADD_ITEM-':
        item = values['OE_IT_ID']
        if not item:
            sg.popup_error('Please select an item.')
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
        window['OE_IT_ID'].update('')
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
