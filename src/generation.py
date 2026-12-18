import numpy as np
from llm_sdk import Small_LLM_Model
from .validation import FunctionDefinition


def initialize_model() -> Small_LLM_Model:
    model = Small_LLM_Model()
    return model


def generate_prompt_tokens(model: Small_LLM_Model, prompt: str) -> str:
    input_ids = model.encode(prompt)
    input_ids = input_ids[0].tolist()

    generated_ids = []
    for _ in range(100):
        logits = model.get_logits_from_input_ids(input_ids)
        next_token_id = int(np.argmax(logits))
        input_ids.append(next_token_id)
        generated_ids.append(next_token_id)

    generated_text = model.decode(generated_ids)

    return generated_text


def format_definition(definition: list[FunctionDefinition]) -> str:
    text = ""
    for function in definition:
        text += f"\nfunction: {function.name}\n"
        text += f"description: {function.description}\n"
        for name, parameter in function.parameters.items():
            text += f"{name}: {parameter.type}\n"
        if function.returns is not None:
            text += f"returns: {function.returns.type}\n"

    return text


def build_prompt(prompt: str, definitions: list[FunctionDefinition]) -> str:
    text = ""
    text += "Instructions:\n"
    text += "You are a function-calling system.\n"
    text += "Do not calculate or execute anything.\n"
    text += "Select exactly one function from the available functions:\n"
    text += f"{format_definition(definitions)}\n"
    text += "Extract the arguments required by that function.\n"
    text += f"This is my user prompt: {prompt}\n"
    text += "Return only a JSON object in this format:\n"
    text += '{"prompt": "user prompt"\n "name": "function_name"\n "parameters": {"argument": value}\n }\n'

    return text
