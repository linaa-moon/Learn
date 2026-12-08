discount = [promocode, promocode1, promocode2]
if apply_sale(promocode or promocode1 or promocode2):
    print("промокод применен")
if apply_sale():
    print("неверный промокод")