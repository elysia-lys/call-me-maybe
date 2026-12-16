from typing import Any
from pydantic import BaseModel, ValidationError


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


def calling_checker(data: list[dict[str, Any]]) -> list[Prompt]:
    prompts = []
    try:
        for item in data:
            prompt = Prompt.model_validate(item)
            prompts.append(prompt)
    except ValidationError as e:
        raise ValueError(f"Invalid prompt data: {e}") from e

    return prompts


def definition_checker(data: list[dict[str, Any]]) -> list[FunctionDefinition]:
    functions = []
    try:
        for item in data:
            function = FunctionDefinition.model_validate(item)
            functions.append(function)
    except ValidationError as e:
        raise ValueError(f"Invalid function definition data: {e}") from e

    return functions


def output_checker(data: list[dict[str, Any]]) -> list[FunctionCall]:
    outputs = []
    try:
        for item in data:
            output = FunctionCall.model_validate(item)
            outputs.append(output)
    except ValidationError as e:
        raise ValueError(f"Invalid output data: {e}") from e

    return outputs
