def merge_sort(items):
    # Get the length of the input list
    items_length = len(items)
    # Create temporary storage for merging
    temporary_storage = [None] * items_length
    # Initialise the size of subsections to 1
    size_of_subsections = 1
    
    while size_of_subsections < items_length:
        for i in range(0, items_length, size_of_subsections * 2):
            # Determine the start and end indices of the two subsections to merge
            first_section_start = i
            first_section_end = min(i + size_of_subsections, items_length)
            second_section_start = first_section_end
            second_section_end = min(second_section_start + size_of_subsections, items_length)
            
            # Define the sections to merge
            sections = (
                (first_section_start, first_section_end),
                (second_section_start, second_section_end)
            )
            
            # Call the merge function to merge the subsections
            merge(items, sections, temporary_storage)
        
        # Double the size of subsections for the next iteration
        size_of_subsections *= 2
    
    return items

def merge(items, sections, temporary_storage):
    (first_section_start, first_section_end), (second_section_start, second_section_end) = sections
    left_index = first_section_start
    right_index = second_section_start
    temp_index = 0
    
    while left_index < first_section_end or right_index < second_section_end:
        if left_index < first_section_end and right_index < second_section_end:
            # Compare string lengths in descending order
            if len(items[left_index]) >= len(items[right_index]):
                temporary_storage[temp_index] = items[left_index]
                left_index += 1
            else:
                temporary_storage[temp_index] = items[right_index]
                right_index += 1
        elif left_index < first_section_end:
            temporary_storage[temp_index] = items[left_index]
            left_index += 1
        else:
            temporary_storage[temp_index] = items[right_index]
            right_index += 1
        temp_index += 1
    
    for i in range(temp_index):
        items[first_section_start + i] = temporary_storage[i]

# Test cases with string lists
# Sample data for testing
sample_list_1 = ["Gandalf", "Frodo", "Aragorn", "Sauron", "Legolas", "Gollum", "Saruman", "Boromir", "Elrond", "Gimli"]
sample_list_2 = ["Voldemort", "Dumbledore", "Hermione", "Hogwarts", "Hufflepuff", "Gryffindor", "Slytherin", "Ravenclaw", "Quidditch", "Patronus"]
sample_list_3 = ["Skywalker", "Palpatine", "Kenobi", "Mandalorian", "Darth Vader", "Stormtrooper", "Tatooine", "Lightsaber", "Millennium Falcon", "Yoda"]


#merge sort and 
print(merge_sort(sample_list_1))
print(merge_sort(sample_list_2))
print(merge_sort(sample_list_3))
