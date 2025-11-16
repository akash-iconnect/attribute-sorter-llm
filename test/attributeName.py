from setup import create_examples, init_bedrock_model, import_json
import os
from dspy.teleprompt import BootstrapFewShot
from dspy.evaluate.metrics import answer_exact_match
from modules.AttributeNameModule import AttributeNameModule

ollama_model_attributeName = init_bedrock_model()

def get_examples(json_file): 
    json_file = os.path.join(os.path.dirname(__file__),'../attributes',json_file)
    translations = import_json(json_file)
    keys = set(translations['inputs'][0].keys())
    keys.remove('attribute_display_name')
    examples = create_examples(translations['inputs'], keys)
    return examples

attr_examples = get_examples('attributeName.json')


def compare(pred, answer, trace=None):
    return pred.attribute_display_name == answer.attribute_display_name



teleprompter = BootstrapFewShot(metric=compare)
compiled_qa = teleprompter.compile(AttributeNameModule(), trainset=attr_examples)

my_list = "XXL, XL,S, M, XS, L"
category_breadcrumb = "Safety > Personal Protection & Clothing > Clothing & Workwear > General Work Clothing > T-Shirts, Vests & Polo Shirts"
pred = compiled_qa(attribute_name="Size", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)


print(ollama_model_attributeName.inspect_history(1))
print(pred)


my_list = "18V, 1.5V, 12V, 10.8V, 14.4V, 28V"
category_breadcrumb = "Tools & Machining > Power Tools > Power Drills > Impact Drills"
pred = compiled_qa(attribute_name="Voltage", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)
compiled_qa.save("./compiled_module/attribute_name_complied.json")
print(ollama_model_attributeName.inspect_history(1))
print(pred)


my_list = "1cm, 5cm, 22cm, 1m, 3inch, 2cm, 50cm"
category_breadcrumb = "Tools & Machining > Measuring & Marking Tools > Measuring and Layout Tools > Tape Measures"
pred = compiled_qa(attribute_name="Size", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)


print(ollama_model_attributeName.inspect_history(1))
print(pred)
