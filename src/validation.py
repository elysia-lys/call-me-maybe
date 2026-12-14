from pydantic import BaseModel

class ParameterDefinition(BaseModel):
    type: str

class Prompt(BaseModel):
    prompt: str 


class FunctionDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, ParameterDefinition]
    returns: ParameterDefinition


class FunctionCall(BaseModel):
    prompt: str
    name: str
    parameters: dict[str, object]


def calling_checker(data):
    prompts = []
    for item in data:
        prompt = Prompt.model_validate(item)
        prompts.append(prompt)

    return prompts

def definition_checker(data):
    functions = []
    for item in data:
        function = FunctionDefinition.model_validate(item)
        functions.append(function)

    return functions

def output_checker(data):
    outputs = []
    for item in data:
        output = FunctionCall.model_validate(item)
        outputs.append(output)

    return outputs

