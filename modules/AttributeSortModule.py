import dspy
from signatures.AttributeSortSignature import AttributeSorter

def validate_attribute_values(list_of_attribute_values, ordered_list_of_attribute_values):
    # Convert comma-separated strings to lists
    attribute_values_list = list_of_attribute_values.split(",")
    ordered_values_list = ordered_list_of_attribute_values.split(",")
    
    # Remove any leading/trailing whitespace from each element
    attribute_values_list = [value.strip() for value in attribute_values_list]
    ordered_values_list = [value.strip() for value in ordered_values_list]

    # Convert lists to sets for comparison
    attribute_values_set = set(attribute_values_list)
    ordered_values_set = set(ordered_values_list)

    # Check if sets are equal, which ensures all elements are present in both, regardless of order
    content_check = attribute_values_set == ordered_values_set
    
    # Both length and content must be valid
    return content_check

def returnDifference(list_of_attribute_values, ordered_list_of_attribute_values):
    # Convert comma-separated strings to lists
    attribute_values_list = list_of_attribute_values.split(",")
    ordered_values_list = ordered_list_of_attribute_values.split(",")
    
    # Remove any leading/trailing whitespace from each element
    attribute_values_list = [value.strip() for value in attribute_values_list]
    ordered_values_list = [value.strip() for value in ordered_values_list]

    # Convert lists to sets for comparison
    attribute_values_set = set(attribute_values_list)
    ordered_values_set = set(ordered_values_list)

    not_present_in_response = attribute_values_set.difference(ordered_values_set)
    not_present_in_resquest = ordered_values_set.difference(attribute_values_set)  
    return not_present_in_response,not_present_in_resquest

class AttributeSortModule(dspy.Module):
    def __init__(self):
        super().__init__()

        self.generate_answer = dspy.ChainOfThought(AttributeSorter)
    
    def forward(self, attribute_name, list_of_attribute_values, category_breadcrumb):
        prediction = self.generate_answer(attribute_name=attribute_name, list_of_attribute_values=list_of_attribute_values, category_breadcrumb=category_breadcrumb)
        
        not_present_in_response,not_present_in_resquest = returnDifference(list_of_attribute_values, prediction.ordered_list_of_attribute_values)

        dspy.Suggest(validate_attribute_values(list_of_attribute_values, prediction.ordered_list_of_attribute_values), 
                     f"Should have all values from List Of Attribute Values. '{', '.join(map(str, not_present_in_response))}' values are missing in Ordered List Of Attribute Values")
        dspy.Suggest(validate_attribute_values(list_of_attribute_values, prediction.ordered_list_of_attribute_values), 
                     f"Should have all values from List Of Attribute Values. '{', '.join(map(str, not_present_in_resquest))}' values were not included in List Of Attribute Values")
        return dspy.Prediction(ordered_list_of_attribute_values=prediction.ordered_list_of_attribute_values)
