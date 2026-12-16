* customer record layout and gui info
* These should be generated using the sd GENERATE command. For now we are doing this manually
* Also may want to modify GENERATE for create the xx_DICT and xx_KEY dyn arrays

equate CM_NAME to 1
equate CM_ADDR          to    2
equate CM_ADDR2         to    3
equate CM_CITY          to    4
equate CM_STATE         to    5
equate CM_ZIP           to    6
equate CM_COUNTRY       to    7
equate CM_STATUS        to    8
equate CM_AR_LIMIT      to    9
equate CM_TERMS         to    10
equate CM_PHONE         to    11
equate CM_FAX           to    12
equate CM_WEB           to    13
equate CM_CONTACT       to    14
equate CM_CONTACT_PHONE to    15
equate CM_CONTACT_EMAIL to    16
equate CM_DFLT_SHIP_ID  to    17
equate CM_REP           to    18
equate CM_SIZE  to    18

*
* It is very important that the KEY and DICT arrays are sized the same (one entry for each record's data field)
* And that the ordering matches the field position within the data record.
* Again, this is something the GENERATE command could do for us!
*
* CUSTOMER record
* 
CM_KEY_NAME = ''
*           Field       Key
*           =======     ========
CM_KEY_NAME<CM_NAME>  = "CM_NAME"
CM_KEY_NAME<CM_ADDR>  = "CM_ADDR"
CM_KEY_NAME<CM_ADDR2> = "CM_ADDR2"
CM_KEY_NAME<CM_CITY>  = "CM_CITY"
CM_KEY_NAME<CM_STATE> = "CM_STATE"
CM_KEY_NAME<CM_ZIP>   = "CM_ZIP"
CM_KEY_NAME<CM_COUNTRY> = "CM_COUNTRY"
CM_KEY_NAME<CM_STATUS> = "CM_STATUS"
CM_KEY_NAME<CM_AR_LIMIT> = "CM_AR_LIMIT"
CM_KEY_NAME<CM_TERMS> = "CM_TERMS"
CM_KEY_NAME<CM_PHONE> = "CM_PHONE"
CM_KEY_NAME<CM_FAX>   = "CM_FAX"
CM_KEY_NAME<CM_WEB>   = "CM_WEB"
*
* the following tells the code that these data items will be loaded into a table
* number at vm pos 3 tells us the col position within a row
*
* rem we treat all mv flds as tables, a mv field not associated with other fields would just be a table with 1 column of data
*
*                                 key         table#  Col#
CM_KEY_NAME<CM_CONTACT> =       "CM_CONTACT":@VM:1:@VM:1
CM_KEY_NAME<CM_CONTACT_PHONE> = "CM_CONTACT":@VM:1:@VM:2
CM_KEY_NAME<CM_CONTACT_EMAIL> = "CM_CONTACT":@VM:1:@VM:3
CM_KEY_NAME<CM_DFLT_SHIP_ID> = "CM_DFLT_SHIP_ID"
CM_KEY_NAME<CM_REP>          = "CM_REP" 

CM_DICT_NAME = ''
CM_DICT_NAME<CM_NAME> = "CM_NAME"
CM_DICT_NAME<CM_ADDR> = "CM_ADDR"
CM_DICT_NAME<CM_ADDR2> = "CM_ADDR2"
CM_DICT_NAME<CM_CITY> = "CM_CITY"
CM_DICT_NAME<CM_STATE> = "CM_STATE"
CM_DICT_NAME<CM_ZIP> = "CM_ZIP"
CM_DICT_NAME<CM_COUNTRY> = "CM_COUNTRY"
CM_DICT_NAME<CM_STATUS> = "CM_STATUS"
CM_DICT_NAME<CM_AR_LIMIT> = "CM_AR_LIMIT"
CM_DICT_NAME<CM_TERMS> = "CM_TERMS"
CM_DICT_NAME<CM_PHONE> = "CM_PHONE"
CM_DICT_NAME<CM_FAX> = "CM_FAX"
CM_DICT_NAME<CM_WEB> = "CM_WEB"
CM_DICT_NAME<CM_CONTACT> = "CM_CONTACT"
CM_DICT_NAME<CM_CONTACT_PHONE> = "CM_CONTACT_PHONE"
CM_DICT_NAME<CM_CONTACT_EMAIL> = "CM_CONTACT_EMAIL"
CM_DICT_NAME<CM_DFLT_SHIP_ID> = "CM_DFLT_SHIP_ID" 
CM_DICT_NAME<CM_REP>          = "CM_REP"

