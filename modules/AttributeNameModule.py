import dspy
from signatures.AttributeNameSignature import AttributeName
class AttributeNameModule(dspy.Module):
    def __init__(self):
        super().__init__()

        self.generate_answer = dspy.ChainOfThought(AttributeName)
    
    def forward(self, attribute_name, list_of_attribute_values, category_breadcrumb):
        prediction = self.generate_answer(attribute_name=attribute_name, list_of_attribute_values=list_of_attribute_values, category_breadcrumb=category_breadcrumb)
        return dspy.Prediction(attribute_display_name=prediction.attribute_display_name)
