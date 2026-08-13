# [TARGET] : utilize all file based modes and his operations

# this take input file as a source to create new one exact source.
def tk_ipt() -> str:
    file = input("\033[93menter input file : must end with .py \033[95m")
    print("\033[0m")
    return file

# print Assertation Error
def assert_err():
    print("!\033[95mfile name is not given [represented state] is NONE.\033[0m")

# fnty ::: create output file 
def crt_file(_file_name_ : str | None = None):
    try:
        assert _file_name_ != None
        open(_file_name_, 'x')
        return _file_name_
    except AssertionError:
            assert_err()
    except FileExistsError:
         pass

# this functionality write exact file
def wrt_fle_data(filename : str | None = None, _line_ : str = ""):
    try:
        assert filename != None
        with open(filename, 'a+') as w_f:
            w_f.write(_line_)
    except AssertionError:
            assert_err()

def wrt_fle():
    new_file = tk_ipt()
    file = crt_file(new_file)
    with open(new_file) as f_o:
        for line in f_o.readlines():
            wrt_fle_data(filename = file, _line_ = line)
            print(f"\033[92mnew file line added to \033[94m{file}\033[0m")# [TARGET] : utilize all file based modes and his operations

def _run_():
     wrt_fle()


if __name__ == '__main__':
    try:
        _run_()
    except Exception as c_p:
         print(c_p)
    finally:
         print("\n\033[95mByteCode executed Successfully.\033[0m")

