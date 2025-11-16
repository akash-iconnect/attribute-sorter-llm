import dspy

class AttributeName(dspy.Signature):
    """Suggest attribute display name"""
    attribute_name = dspy.InputField(desc="Name of the attribute")
    list_of_attribute_values = dspy.InputField(desc="a list of attribute value")
    category_breadcrumb = dspy.InputField(desc="Breadcrumb of the category to which the attribute belongs")
    attribute_display_name = dspy.OutputField(desc="Identifiable attribute display name")
    
