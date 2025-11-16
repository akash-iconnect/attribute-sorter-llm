import dspy
import time
from fastapi import FastAPI, HTTPException
from modules.AttributeSortModule import AttributeSortModule
from modules.AttributeNameModule import AttributeNameModule
from modules.AttributeIsAlphaNumeric import AttributeIsAlphaNumeric
from pydantic import BaseModel
from setup import init_bedrock_model, get_bedrock_config, get_openai_config
from utils.common import are_all_numeric_strings, contains_false


app = FastAPI()

ollama_model = init_bedrock_model()

attribute_sorting_compiled_qa = AttributeSortModule().activate_assertions()
attribute_sorting_compiled_qa.load("./compiled_module/attribute_sort_compiled.json")

attribute_name_compiled_qa = AttributeNameModule()
attribute_name_compiled_qa.load("./compiled_module/attribute_name_complied.json")

attribute_is_alpnanumeric_sort_compiled_qa = AttributeIsAlphaNumeric()
attribute_is_alpnanumeric_sort_compiled_qa.load("./compiled_module/attribute_is_alphanumeric_sort_compiled.json")

class AttributeInfo(BaseModel):
    attribute_name: str
    attribute_values: list[str]
    category_breadcrumb: str

@app.post("/")
async def sort_attributes(request_body: AttributeInfo):
    start_time = time.time() 

    print(request_body.dict())
    print(f"Length of attributes: {len(request_body.attribute_values)}")

    should_skip_llm_sort = are_all_numeric_strings(request_body.attribute_values)

    if should_skip_llm_sort:
        end_time = time.time()
        print(f"Route / processing time: {end_time - start_time:.4f} seconds")
        return {
            "sortedAttributeValues": [],
            "isAlphaNumericSort": True
        }
    
    try:
        is_alphanumeric_sort = False
        # Calling llm to get is_alphanumeric_sort
        with dspy.context(lm=get_bedrock_config(), temperature=0.2):
            is_alphanumeric_sort_pred = attribute_is_alpnanumeric_sort_compiled_qa(attribute_name=request_body.attribute_name, list_of_attribute_values=','.join(request_body.attribute_values), category_breadcrumb=request_body.category_breadcrumb)
            is_alphanumeric_sort = not contains_false(is_alphanumeric_sort_pred.is_alpha_numeric_sort)

        ordered_list_of_attribute_values = []
        print('is_alphanumeric_sort: ', is_alphanumeric_sort)

        if not is_alphanumeric_sort:
            # Calling llm to sort attributes
            with dspy.context(lm=get_openai_config(), temperature=0.4):
                attribute_sort_pred = attribute_sorting_compiled_qa(attribute_name=request_body.attribute_name, list_of_attribute_values=','.join(request_body.attribute_values), category_breadcrumb=request_body.category_breadcrumb)
                ordered_list_of_attribute_values = attribute_sort_pred.ordered_list_of_attribute_values.split(",")

        end_time = time.time()
        print(f"Route / processing time: {end_time - start_time:.4f} seconds")
        
        return {
            "sortedAttributeValues": ordered_list_of_attribute_values,
            "isAlphaNumericSort": is_alphanumeric_sort
            }
    
    except Exception as e:
        print(f"Exception occurred with payload: {request_body.dict()}")
        print(f"Error details: {str(e)}")
        raise HTTPException(status_code=500, detail="An error occurred during processing sort_attributes.")


@app.get("/health-status")
async def health_status():
    return {
        "status": "AVAILABLE",
        "description": "Service status for attribute-llm-sorter"
    }