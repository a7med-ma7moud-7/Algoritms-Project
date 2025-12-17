def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]['id'] <= right[j]['id']:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(students):
    if len(students) <= 1:
        return students

    mid = len(students) // 2
    left = merge_sort(students[:mid])
    right = merge_sort(students[mid:])

    return merge(left, right)

students = [
    {"id": 104, "name": "Ahmed"},
    {"id": 101, "name": "Sara"},
    {"id": 109, "name": "Mohamed"},
    {"id": 102, "name": "Laila"},
    {"id": 105, "name": "Omar"}
]

sorted_students = merge_sort(students)
print("ترتيب الطلاب حسب رقم الطالب (ID):")
for student in sorted_students:
    print(f"ID: {student['id']} | Name: {student['name']}")
