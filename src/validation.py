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
    returns: ParameterDefinition | None = None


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
        error = e.errors()[0]
        field = ".".join(str(x) for x in error["loc"])
        raise ValueError(
                f"Invalid prompt data: "
                f"{field} - {error['msg']}"
                ) from e

    return prompts


def definition_checker(data: list[dict[str, Any]]) -> list[FunctionDefinition]:
    functions = []
    try:
        for item in data:
            function = FunctionDefinition.model_validate(item)
            functions.append(function)
    except ValidationError as e:
        error = e.errors()[0]
        field = ".".join(str(x) for x in error["loc"])
        raise ValueError(
                f"Invalid function definition data: "
                f"{field} - {error['msg']}"
                ) from e

    return functions


def output_checker(data: list[dict[str, Any]]) -> list[FunctionCall]:
    outputs = []
    try:
        for item in data:
            output = FunctionCall.model_validate(item)
            outputs.append(output)
    except ValidationError as e:
        error = e.errors()[0]
        field = ".".join(str(x) for x in error["loc"])
        raise ValueError(
                f"Invalid output data: "
                f"{field} - {error['msg']}"
                ) from e

    return outputs
