import argparse
import numpy as np
from .generation import (
        initialize_model, generate_prompt_tokens,
        format_definition, build_prompt
        )
from .input_loader import load_json
from .validation import calling_checker, definition_checker


def main() -> None:
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--functions_definition",
        default="data/input/functions_definition.json"
    )

    parser.add_argument(
        "--input",
        # default="data/input/function_calling_tests.json"
        default="data/input/test_prompt.json"
    )

    parser.add_argument(
        "--output",
        default="data/output/function_calls.json"
    )

    args = parser.parse_args()

    prompt_data = load_json(args.input)
    definition_data = load_json(args.functions_definition)

    validated_prompts = calling_checker(prompt_data)
    validated_definitions = definition_checker(definition_data)

    model = initialize_model()

    complete_prompt = build_prompt(
        validated_prompts[0].prompt,
        validated_definitions
        )

    result = generate_prompt_tokens(model, complete_prompt)

    print("\n--- COMPLETE PROMPT ---")
    print(result)

    print("test complete")
