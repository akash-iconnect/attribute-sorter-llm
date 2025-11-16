import dspy

class AttributeIsAlphaNumericSignature(dspy.Signature):
    """Determines if the given list of attribute values should be sorted in 
    alphanumeric order or requires a different logical ordering."""
    attribute_name = dspy.InputField(desc="Name of the attribute")
    list_of_attribute_values = dspy.InputField(desc="comma separated list of attribute values")
    category_breadcrumb = dspy.InputField(desc="Category breadcrumb of the attribute")
    is_alpha_numeric_sort = dspy.OutputField(desc="Boolean indicating whether the list should be sorted alphanumerically (true) or if it requires a custom logical ordering (false).")