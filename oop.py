class error(Exception):
    def __init__(self,reson):
        self.reson=reson
        super().__init__(f"error:{reson}")


class Product:
    def __init__(self,id,title,price,stock):
        self.id=id
        self.title=title
        self.set_price(price)
        self.stock=stock
    def __str__(self):
        return f"product info : title:{self.title} , price:{self.__price} , stock:{self.stock} "
    def set_price(self,price):
        if price<0:
            raise error("")
        self.__price=price
    def update_price(self,new_price):
        if new_price<=0:
            raise error("")
        self.__price=new_price
        print(f"new_price:{self.__price}")
    def update_stock(self,stock):
        if self.stock+stock<0:
            raise error("")
        self.stock+=stock
    def get_price(self):
        return self.__price


class Walet():
    def __init__(self,walet):
        self.set_money(walet)
    def set_money(self,money):
        if money<0:
            raise error("")
        self.__walet=money
    def update_walet(self,money):
        if self.__walet+money<0:
            raise error("")
        self.__walet+=money
        
    def get_walet(self):
        return self.__walet
    

class Customer:
    def __init__(self,name,walet):
        self.name=name
        self.walet=Walet(walet)
        self.cart=[]
    def add_to_cart(self,pro,qty):
        if pro.stock<qty:
            raise error("")
        item=Cartitem(pro,qty)
        self.cart.append(item) 
    def remove_from_cart(self,pro):
        for item in self.cart:
            if item.pro==pro:
                self.cart.remove(item)
                print(f"cust:remove_old_pro{self.cart}")
                return
    def check_enough_money(self,money):
        if self.walet.get_walet()<money:
            raise error("")
        
    def buy(self):
        orders=Order(self,self.cart)


class Cartitem:
    def __init__(self,pro,qty):
        self.pro=pro
        self.qty=qty
    def get_total(self):
        return self.pro.get_price()*self.qty
    def update_qty(self,qty):
        self.qty+=qty
    def __str__(self):
        return f"{self.pro.title} x {self.qty} -> {self.get_total()}"

class Order:
    def __init__(self,customer,items):
        self.customer=customer
        self.items=items
        self.status=("calncelled","paid")
        self.TotalPrice=0
    def calculation(self):
        for item in self.items:
            self.TotalPrice+=item.get_total()
            item.pro.update_stock(-item.qty)
    def completorder(self):
        self.customer.walet.update_walet(-self.TotalPrice)
        
        
class store:
    def __init__(self,):
        self.products=[]
        self.member=[]
        self.ordery=[]
    def add_product(self,):
    




p=Product(1,"iphon",250,3)
p1=Product(2,"carpet",100,2)
c=Customer("sarina",15000)
c.add_to_cart(p,3)