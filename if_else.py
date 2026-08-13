# [TARGET] : about if-else

# for testing the with block can handle bool True like.
with open('if.py') as a: # if True than goto this intentation block then enter this with block.
    if a == True: print("That`S Cool")


r'''
main difference of if and with block if takes condition as at the condition we doesn`t give alias name at block creation time.
but with is work done differently is enrty the block if true but is safly open and close the  block. better for file handling and databse operations.
and is safely opening the operation specified at block creation. so, we can give alias name to that opertion in with safly open block.
'''

def rtn(value : int)-> None:
    print(f"Value : {value}")

if __name__ == '__main__':
    if not True:
        rtn(1)
    else:
        rtn(0)
