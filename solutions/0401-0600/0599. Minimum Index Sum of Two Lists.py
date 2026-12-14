from typing import List

class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        # Create a dictionary to store the indices of each string in list1
        index_dict = {list1[i]: i for i in range(len(list1))}
        
        # Initialize the minimum index sum to be the sum of the maximum possible indices
        min_index_sum = len(list1) + len(list2)
        
        # Initialize a list to store the common strings with the least index sum
        common_strings = []
        
        # Iterate through each string in list2
        for j in range(len(list2)):
            # Check if the string is in list1
            if list2[j] in index_dict:
                # Calculate the index sum of the common string
                index_sum = j + index_dict[list2[j]]
                
                # If the index sum is smaller than the minimum index sum so far, update the list of common strings and the minimum index sum
                if index_sum < min_index_sum:
                    common_strings = [list2[j]]
                    min_index_sum = index_sum
                # If the index sum is equal to the minimum index sum so far, add the string to the list of common strings
                elif index_sum == min_index_sum:
                    common_strings.append(list2[j])
        
        # Return the list of common strings with the least index sum
        return common_strings
