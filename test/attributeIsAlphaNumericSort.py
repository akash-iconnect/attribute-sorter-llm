from setup import create_examples, init_bedrock_model, import_json
import os
from dspy.teleprompt import BootstrapFewShot
from dspy.evaluate.metrics import answer_exact_match
from modules.AttributeIsAlphaNumeric import AttributeIsAlphaNumeric

ollama_model = init_bedrock_model()

def get_examples(json_file): 
    json_file = os.path.join(os.path.dirname(__file__),'../attributes',json_file)
    translations = import_json(json_file)
    keys = set(translations['inputs'][0].keys())
    keys.remove('is_alpha_numeric_sort')
    examples = create_examples(translations['inputs'], keys)
    return examples

attr_examples = get_examples('alphanumericSort.json')


def compare(pred, answer, trace=None):
    return pred.is_alpha_numeric_sort == answer.is_alpha_numeric_sort


# config = dict(max_bootstrapped_demos=3, max_labeled_demos=3, num_candidate_programs=10, num_threads=4)

teleprompter = BootstrapFewShot(metric=compare)
compiled_qa = teleprompter.compile(AttributeIsAlphaNumeric(), trainset=attr_examples)

my_list = "XXL, XL,S, M, XS, L"
category_breadcrumb = "Safety > Personal Protection & Clothing > Clothing & Workwear > General Work Clothing > T-Shirts, Vests & Polo Shirts"
pred = compiled_qa(attribute_name="Size", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)
print(ollama_model.inspect_history(1))
print(pred)


my_list = "18V, 1.5V, 12V, 10.8V, 14.4V, 28V"
category_breadcrumb = "Tools & Machining > Power Tools > Power Drills > Impact Drills"
pred = compiled_qa(attribute_name="Voltage", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)
compiled_qa.save("./compiled_module/attribute_is_alphanumeric_sort_compiled.json")
print(ollama_model.inspect_history(1))
print(pred)


my_list = "1cm, 5cm, 22cm, 1m, 3inch"
category_breadcrumb = "Tools & Machining > Measuring & Marking Tools > Measuring and Layout Tools > Tape Measures"
pred = compiled_qa(attribute_name="Size", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)

my_list = '110 - 145, Min 130, Max 170, Min-95, 100, Min 70, Min-130, Max-100, Min 95, 145, Max-170, Max125, Max-125, Min-70, 70 - 110, 80 - 150, 100 - 200, Max 100, 70, 60 - 100, 120 - 190'
category_breadcrumb = "Welding, Brazing & Soldering>Welders>ARC Welding>ARC Welding Electrodes"
pred = compiled_qa(attribute_name="Amperage", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)

my_list = '1V, 53V, 22V, 17A, 12A, 17A, 15A, 79V, 13A, 2V, 66V, 5A, 85V, 59V, 1V, 44V, 10A, 82V, 61V, 96V, 43V, 11A, 4A, 9A, 11A, 22A, 120V'
category_breadcrumb = "Welding, Brazing & Soldering>Welders>ARC Welding>ARC Welding Electrodes"
pred = compiled_qa(attribute_name="Voltage", list_of_attribute_values=my_list, category_breadcrumb=category_breadcrumb)

print(ollama_model.inspect_history(8))
print(pred)