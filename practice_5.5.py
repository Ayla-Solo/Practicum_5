# 1f - 0.453592 kg
# 1d - 0.0254 m
# IMT - mass(kg) / height(m)^2
pounds = float(input("Введите вес в фунтах: "))
inchs = float(input("Введите высоту в дюймах: "))
pounds_kg = pounds * 0.453592
inchs_m = inchs * 0.0254

imt = pounds_kg / (inchs_m ** 2)
if imt < 16:
    print("выраженный дефицит массы тела")
if 16<= imt <= 18.49:
    print("недостаточная масса тела")
if 18.5 <= imt <= 24.99:
    print("норма")
if 25 <= imt <= 29.99:
    print("избыточная масса тела")
if 30 <= imt <= 34.99:
    print("ожирение первой степени")
if 35 <= imt <= 39.99:
    print("ожирение второй степени")
if 40<=imt:
    print("ожирение третьей степени")