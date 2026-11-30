class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=1-(discount/100)
        l=len(products)
        self.prod_pric={}
        for i in range(l):
            self.prod_pric[products[i]]=prices[i]
        self.c=0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.c=(self.c+1)%self.n
        bill=0
        l=len(product)
        for i in range(l):
            bill+=self.prod_pric[product[i]]*amount[i]
        if self.c==0:
            bill*=self.discount
        return bill

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
