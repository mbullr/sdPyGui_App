* ahip_to record layout and gui info
* These should be generated using the sd GENERATE command. For now we are doing this manually
* Also may want to modify GENERATE for create the xx_DICT and xx_KEY dyn arrays

equate CS_NAME to 1
equate CS_ADDR          to    2
equate CS_ADDR2         to    3
equate CS_CITY          to    4
equate CS_STATE         to    5
equate CS_ZIP           to    6
equate CS_COUNTRY       to    7
equate CS_STATUS        to    8
equate CS_PHONE         to    9
equate CS_FAX           to    10
equate CS_SIZE to    10

*
* It is very important that the KEY and DICT arrays are sized the same (one entry for each record's data field)
* And that the ordering matches the field position within the data record.
* Again, this is something the GENERATE command could do for us!
*
* SHIP_TO records
*
CS_KEY_NAME = ''
CS_KEY_NAME<CS_NAME> = "CS_NAME"
CS_KEY_NAME<CS_ADDR> = "CS_ADDR"
CS_KEY_NAME<CS_ADDR2> = "CS_ADDR2"
CS_KEY_NAME<CS_CITY> = "CS_CITY"
CS_KEY_NAME<CS_STATE> = "CS_STATE"
CS_KEY_NAME<CS_ZIP> = "CS_ZIP"
CS_KEY_NAME<CS_COUNTRY> = "CS_COUNTRY"
CS_KEY_NAME<CS_STATUS> = "CS_STATUS"
CS_KEY_NAME<CS_PHONE> = "CS_PHONE"
CS_KEY_NAME<CS_FAX> = "CS_FAX"


CS_DICT_NAME = ''
CS_DICT_NAME<CS_NAME> = "CS_NAME"
CS_DICT_NAME<CS_ADDR> = "CS_ADDR"
CS_DICT_NAME<CS_ADDR2> = "CS_ADDR2"
CS_DICT_NAME<CS_CITY> = "CS_CITY"
CS_DICT_NAME<CS_STATE> = "CS_STATE"
CS_DICT_NAME<CS_ZIP> = "CS_ZIP"
CS_DICT_NAME<CS_COUNTRY> = "CS_COUNTRY"
CS_DICT_NAME<CS_STATUS> = "CS_STATUS"
CS_DICT_NAME<CS_PHONE> = "CS_PHONE"
CS_DICT_NAME<CS_FAX> = "CS_FAX"

