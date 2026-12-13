# created (2024)


def show_info(appr, res):
    print(f"Approach: {appr}, \n Result: {res}")


def calc(sqrt: float, approach: float, result: float):
    if show_steps:
        show_info(approach, result)
    new_result = sqrt / approach
    new_approach = (new_result + approach) / 2

    if new_result == result and approach != 1:
        return result
    return calc(sqrt, new_approach, new_result)


if __name__ == "__main__":
    show_steps: bool = True
    inp = input("Enter square root: (int)")
    if not inp.isdigit():
        print("Please enter valid number!")
        exit()

    print(f"Square root: {inp}\n")
    print("Solution: ", calc(float(inp), 1, float(inp)))
    # print("Solution: ", calc(float(inp), 20, float(inp)))
