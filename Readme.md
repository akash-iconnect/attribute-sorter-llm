## Installation
- Make sure you have python installed with version closer to the one used in docker file.
- Install poetry in your local machine (similar to npm)
    https://python-poetry.org/docs/#installing-with-the-official-installer
- Run "poetry install"
    
## Running Training/compilation files
- Attributes folder has json which consists of training data. Any changes to training data or changes in llm model (model version or temperature) will need recompilation.
- There are 3 scripts (in test folder) for each task to compile training data to compiled training data.
- Once we run these scripts, respective compiled training data will be generated in compiled_module folder.
run below command to generate compiled attribute file for AttributeNameSignature
```python -m test.attributeSort  ```
- Once we have compiled training data in compiled_module folder, we can use this json for generating result from llm model. (check main.py file)
```
attribute_sorting_compiled_qa = AttributeSortModule().activate_assertions()
attribute_sorting_compiled_qa.load("./compiled_module/attribute_sort_compiled.json")
```
- In main.py file, we are loading all the compiled training jsons and using them to get results from llm model, this file also expose api endpoint. 

## Running fastapi server
- To run fastapi server - 
```uvicorn main:app --reload ```

## Running fastapi server with docker
- ```docker build -t attribute-sorter-llm -f Dockerfile --progress=plain .```
- ```docker run -p 3000:3000 -it --rm attribute-sorter-llm ```
