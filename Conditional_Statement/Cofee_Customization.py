order_size = "Medium"
extra_shot = "True"

if extra_shot:
    cofee = order_size + " cofee with an extra shot"
else:
    cofee = order_size + "cofee"

print("Order:", cofee)