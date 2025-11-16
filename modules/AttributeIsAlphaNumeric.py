import dspy
from signatures.AttributeIsAlphaNumericSignature import AttributeIsAlphaNumericSignature

class AttributeIsAlphaNumeric(dspy.Module):
    def __init__(self):
        super().__init__()

        self.is_alpha_numeric_sort = dspy.ChainOfThought(AttributeIsAlphaNumericSignature)
    
    def forward(self, attribute_name, list_of_attribute_values, category_breadcrumb):
        prediction = self.is_alpha_numeric_sort(attribute_name=attribute_name, list_of_attribute_values=list_of_attribute_values, category_breadcrumb=category_breadcrumb)
        
        return dspy.Prediction(is_alpha_numeric_sort=prediction.is_alpha_numeric_sort)
