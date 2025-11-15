#basics and creation
#- Create a set from the list [1, 2, 2, 3, 4, 4]. What happens to duplicates?

set1 = {1, 2, 2, 3, 4, 4}
print(set1)

#- Convert "Cybersecurity" into a set of unique characters.

text = 'cybersecurity'
uniq_char =set(text)
print(uniq_char)

#- Check if 5 is in the set {1, 3, 5, 7}

num_set = {1,3,5,7}
print(5 in num_set)

#adding and removing
#- Add "Python" to the set topics = {"OS", "Security"}.

topics_set = {"OS", "Security"}
topics_set.add('Python')
print(topics_set)

#- Remove "OS" from the set topics = {"OS", "Python", "Security"}.

topics_set.remove('OS')
print(topics_set)

#- Use .discard() to remove "Linux" from topics 

topics_set.discard('Linux')
print(topics_set)

#set operations
#- Find the union of a = {1, 2, 3} and b = {3, 4, 5}

a = {1,2,3}
b = {3,4,5}
print(a.union(b))

#- Find the intersection of a = {1, 2, 3} and b = {3, 4, 5}.

a = {1,2,3}
b = {3,4,5}
print(a.intersection(b))

#- Find the difference a - b and b - a

print(a.difference(b))
print(b.difference(a))

#advenced logic
#- Check if a = {1, 2} is a subset of b = {1, 2, 3}.

a ={1,2}
b = {1,2,3}
print(a.issubset(b))

#- Check if a = {1, 2, 3} and b = {4, 5} are disjoint.

a = {1,2,3}
b = {4,5}
print(a.isdisjoint(b))

#- Use .symmetric_difference() to find elements in either a or b but not both

a = {1,2,3}
b ={3,4,5}
print(a.symmetric_difference(b))

#iteration and conversion
#- Loop through a set and print each element.

loop_set = {1,3,5,34}
for i in loop_set:
    print(i)

#- Convert a set to a sorted list.

set2 = {1,34,5,2,2,2}
set_list = sorted(set2)
print(set_list)

#- Count how many vowels are in the set created from "Cybersecurity".

text = 'cybersecurity'
uniq_set = set(text)
count = 0
for i in uniq_set:
    if i in 'aeiou':
        count+=1
print(count)

#real world logic
# - You have two sets: attended = {"Alice", "Bob", "Charlie"} and submitted = {"Bob", "Charlie", "David"}. Find:
# - Students who attended but didn’t submit
# - Students who submitted but didn’t attend
# - Students who did both

attended = {"Alice", "Bob", "Charlie"}
submitted = {"Bob", "Charlie", "David"}
print(f'attended but didn submit: {attended.difference(submitted)}')
print(f'submitted but didnt attend:{submitted.difference(attended)}')
print(f'did both:{attended.intersection(submitted)}')

#- Given skills = {"Python", "Linux", "OS", "Security"}, check if "Python" and "C++" are in the set.

skills = {"Python", "Linux", "OS", "Security"}
print('Python'in skills)
print('c++' in skills)

#- Remove all vowels from the set of characters in "Cybersecurity".

text =  "Cybersecurity"
uniq_char = set(text)
vowels = 'aeiou'
for i in vowels:
    uniq_char.discard(i)
print(uniq_char)

# Set Operations Deep Div
#- Use .difference_update() to remove all elements of b from a

a={1,2,3,4,5}
b ={3,4,5,6}
a.difference_update(b)
print(a)

#- Use .intersection_update() to keep only common elements between two sets.

a ={1,2,3,4,5}
b={3,4,5,8,9}
a.intersection_update(b)
print(a)

#- Use .symmetric_difference_update() to update a set with elements in either but not both.

a = {1,2,3,4,5}
b = {3,4,5,9,8}
a.symmetric_difference_update(b)
print(a)

#set comparisons
#- Check if a = {1, 2} is a proper subset of b = {1, 2, 3}

a = {1,2}
b ={1,2,3}
print(a.issubset(b))

#Check if two sets are equal even if their order is differen

set1 ={1,2,3}
set2 ={3,2,1}
print('seta are equal:',set1 == set2)

#- Create two sets with no common elements and verify they are disjoint.

a = {1,3,5,3,4}
b = {8,9,7,9}
print(a.isdisjoint(b))
