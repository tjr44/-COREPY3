# [TARGET] : ifelseif ladder 

# [IMPLE] : ladder if else algorithm

YES = 'yes'

def realcode(rtn : int):
    f : tuple = (' a' , 'b' , 'c')
    for indexs, fruits in enumerate(f):
        print('%2d, %s'%(indexs,fruits))
    return print(rtn)

def ifelseifladder(yes : bool):
    # implemening of ifelseif ladder
    if not yes:
            realcode(1)
    elif not yes:
            realcode(1.2)
    elif not yes:
            realcode(1.3)
    elif not yes:
            realcode(1.4)
    else:
            realcode(0)
         
    
def _run_(yesorno):
    ifelseifladder(yesorno)

if __name__ == '__main__':
    _run_(YES)
