fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# ใช้ list comprehension เพื่อกรองผลไม้ที่มีอักษร 'a'
fruits_with_a = [fruit for fruit in fruits if 'a' in fruit]

print(fruits_with_a)
