def make_juice(fruit):
    return f"{fruit}+🥤"

def add_ice(juice):
    return f"{juice}+🧊"

def add_sugar(iced_juice):
    return f"{iced_juice}+🍬"

print("주스를 만들어보자")
juice = make_juice("🍎")
print(juice)
print("얼음을 넣어보자")
cold_juice = add_ice(juice)
print(cold_juice)
print("달게 만들어보자")
perfect_juice = add_sugar(cold_juice)
print(perfect_juice)
print("사과주스 완성!\n🧃")
