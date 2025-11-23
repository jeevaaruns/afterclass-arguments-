def shutdown(key):
    if key=='yes':
        print('use Alt + F4,shutdown processing')
        return True
    
    elif key=='no':
        print('aborted shutdown process')
        
    else:
        print('invalid key')
        return False
key=input('DO you want to shutdown the system : ')
print(shutdown(key))