
data1 = [4, 7, 11, 17, 18, 23, 28, 31]
key = int(input("Enter the number to search:"))
item_found = False
low = 0
high = len(data1)-1
while low <= high:
    mid = (low + high) // 2
    if key == data1[mid]:
        item_found = True
        print("item found at index:", mid)
        break
    elif key < data1[mid]:
        high = mid - 1
    else:
        low = mid + 1
if item_found == False:
    print("Item not found in the list.")