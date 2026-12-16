import argparse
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
        default="data/input/function_calling_tests.json"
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

    print("test complete")
