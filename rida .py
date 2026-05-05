#M01
a = [1,2,4,2,5,2,6]
a .remove(2)
a.remove(2)
a.remove(2)
print(a)
# another method
a = [1, 2, 4, 2, 5, 2, 6]
result = []
for x in a:
    if x != 2:
        result = result + [x]

print(result)
#M02
nums = [9, 2, 11, 7, 11, 3]
largest = -1
second_largest = -1
for n in nums:
    if n > largest:
        second_largest = largest
        largest = n
    elif n > second_largest and n != largest:
        second_largest = n

print("Second Largest:", second_largest)
#M03
a = [10, 20, 30, 40, ]
rotated = a[1:] + a[:1]
print(rotated)
#M04
a = [1, 2, 3, 4, 5]
k = int(input("Enter index k: "))  
val = 99
a = a[:k] + [val] + a[k:]
print(a)
#M05
a = [5, 6, 7, 8, 9, 10]
k = int(input("Enter index k to delete: "))
for i in range(k, len(a) - 1):
    a[i] = a[i + 1]
a.pop()
print(a)
#M06
text = input("Enter a sentence: ")
words = text.split()
longest_word = words[0]
for word in words:
    if len(word) > len(longest_word):
        longest_word = word
print("Longest word:", longest_word)
print("Length:", len(longest_word))
#M07
text = input("Enter a sentence: ")
words = text.split()
result = " | ".join(words)
print(result)
#M08
a = [3, 3, 2, 3, 1, 2, 4, 4]
unique_list = []
for num in a:
    if num not in unique_list:
        unique_list.append(num)

print(unique_list)
#M09
a = [1, 1, 1, 2, 2, 3, 4, 4]
seen = []
for num in a:
    if num not in seen:
        count = 0
        for item in a:
            if item == num:
                count += 1
        print(num, "appears", count, "times")
        seen.append(num)
#M10
a = [8, 3, 5, 2, 9, 1]
n = len(a)
for i in range(n):
    for j in range(0, n - i - 1):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]

print("Sorted list:", a)