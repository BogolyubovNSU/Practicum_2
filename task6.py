weight_in_pounds = float(input('Введите вес в фунтах:\n'))
height_in_inches = float(input('Введите рост в дюймах:\n'))
BMI = (weight_in_pounds * 0.453592) / ((height_in_inches * 0.0254) ** 2)
print(round(BMI, 2))