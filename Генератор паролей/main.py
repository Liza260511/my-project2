import interface
import generator
def generate():
    interface.code.delete(0,'end')
    check_box1=interface.lowecase.get()
    check_box2=interface.uppercase.get()
    check_box3=interface.number.get()
    check_box4=interface.symbols.get()
    spinlowercase=int(interface.spin_lowercase.get())
    spinuppercase=int(interface.spin_uppercase.get())
    spinnumbers=int(interface.spin_numbers.get())
    spinsymbols=int(interface.spin_symbols.get())
    for j in range(5):
        password=generator.generate_password(check_box1,check_box2,check_box3,check_box4,spinlowercase,spinuppercase,spinnumbers,spinsymbols)
        interface.code.insert('end',password)
interface.button.config(command=generate)
interface.window.mainloop()
    
