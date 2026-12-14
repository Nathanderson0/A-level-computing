with open('santas_list.txt') as f:
    print(f.read(32))
    print(f.tell())
    cursor_pos = f.seek(40)

with open('santas_list.txt', 'r+b') as f:
    f.seek(40)
    f.write(b'1234')

kjasdlkfjasdl;f
sdflkjasdlkfjsdalfkasdf
asdflkjasd;lkjasdfl