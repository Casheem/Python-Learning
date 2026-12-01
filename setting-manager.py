test_settings = {'theme':'dark','language':'English',
'notifications':'enabled'}
def add_setting(test_settings,settings_pair):
    key,value = settings_pair
    lowercase_key = key.lower()
    lowercase_value = value.lower()
    
    if lowercase_key in test_settings:
        return f"Setting '{lowercase_key}' already exists! Cannot add a new setting with this name."
    else:
        test_settings[lowercase_key] = lowercase_value
        return f"Setting '{lowercase_key}' added with value '{lowercase_value}' successfully!"
    
    

def update_setting(test_settings,settings_pair):
    key,value = settings_pair
    lowercase_key = key.lower()
    lowercase_value = value.lower()
   
    if lowercase_key in test_settings:
        test_settings[lowercase_key] = lowercase_value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return  f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(test_settings,key):
    lowercase_key = key.lower()
      
    if lowercase_key in test_settings:
        test_settings.pop(lowercase_key,None)
        return f"Setting '{lowercase_key}' deleted successfully!"
    else:
        return 'Setting not found!' 
    
def view_settings(test_settings):
    if test_settings == {}:
        return 'No settings available.'
    else:
        result = f'Current User Settings:\n'
        for key,value in test_settings.items():
            result += f'{key.capitalize()}: {value}\n'
        return result

print(view_settings(test_settings))
