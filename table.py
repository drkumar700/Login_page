#num=4
#for i in range(1,11):
 #   print(f'{num}X{i}={num*i}')

 #class function in pytest
class print_tables:
    def __init__(self, num):
        self.num=num
    def print_table(self):
        for i in range(1,11):
            f=open("raju.txt", 'w')
            print(f'{self.num}X{i}={self.num*i}',file=f)

obj=print_tables(5)
obj.print_table()
