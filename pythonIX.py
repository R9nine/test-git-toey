import math

def rectangle_area(width, length):
    """
    คำนวณพื้นที่ของสี่เหลี่ยมผืนผ้า
    :param width: ความกว้างของสี่เหลี่ยมผืนผ้า
    :param length: ความยาวของสี่เหลี่ยมผืนผ้า
    :return: พื้นที่ของสี่เหลี่ยมผืนผ้า
    """
    return width * length

def trapezoid_area(base1, base2, height):
    """
    คำนวณพื้นที่ของสี่เหลี่ยมคางหมู
    :param base1: ความยาวของฐานใหญ่
    :param base2: ความยาวของฐานเล็ก
    :param height: ความสูงของสี่เหลี่ยมคางหมู
    :return: พื้นที่ของสี่เหลี่ยมคางหมู
    """
    return 0.5 * (base1 + base2) * height

def equilateral_triangle_area(side):
    """
    คำนวณพื้นที่ของสามเหลี่ยมด้านเท่า
    :param side: ความยาวด้านของสามเหลี่ยมด้านเท่า
    :return: พื้นที่ของสามเหลี่ยมด้านเท่า
    """
    return (math.sqrt(3) / 4) * (side ** 2)

# ตัวอย่างการใช้งาน
print("พื้นที่สี่เหลี่ยมผืนผ้า:", rectangle_area(5, 10))  # Output: 50
print("พื้นที่สี่เหลี่ยมคางหมู:", trapezoid_area(4, 6, 5))  # Output: 25
print("พื้นที่สามเหลี่ยมด้านเท่า:", equilateral_triangle_area(6))  # Output: 15.588457268119896
