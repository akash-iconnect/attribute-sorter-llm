import dspy

class AttributeSorter(dspy.Signature):
    """Sort Attributes into logical ascending order. Return only the sorted list of attribute values without adding any extra information. Do not repeat the attribute name, do not include any text other than the sorted list."""
    attribute_name = dspy.InputField(desc="Name of the attribute")
    list_of_attribute_values = dspy.InputField(desc="comma separated list of attribute values")
    category_breadcrumb = dspy.InputField(desc="Category breadcrumb of the attribute")
    ordered_list_of_attribute_values = dspy.OutputField(desc="Logically Ascending Ordered list of same attribute values")
    