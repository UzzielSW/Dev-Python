my_globals = {'a':8,'xor': 12, 'xand': 2}
my_local = {'x':15}
exec('print(a*x)',my_globals,my_local)
str = 'x = 50\ny=9\nprint("sum =", x+y)'
exec(str)
exec('\nprint("div =", xor//xand)',my_globals,my_globals)
