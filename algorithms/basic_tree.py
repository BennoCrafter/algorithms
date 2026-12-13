class Node:
    def __init__(self, value, count=0, children={}) -> None:
        self.value: str = value
        self.count: int = count
        self.children: dict[str, Node] = children

    def add_child(self, child) -> None:
        self.children[child.value] = child

    def __str__(self) -> str:
        return f"{self.value} ({self.count})"


def load_corpus(filename):
    with open(filename, "r") as f:
        return f.read().replace("\n", "")


def print_tree(node, level=0):
    # thank u copilot for this code
    print("  " * level + str(node))
    for child in node.children.values():
        print_tree(child, level + 1)


if __name__ == "__main__":
    example_text = load_corpus("resources/example_corpus.txt")
    root = Node("root", 0, {})
    # Tokenize the text
    tokenized_text = [sent.split() for sent in example_text.split(".")]
    # Create the tree
    for sent in tokenized_text:
        if not sent:
            continue
        current_node = root
        for word in sent:
            word = word.strip()
            if word in current_node.children:
                current_node = current_node.children[word]
                current_node.count += 1
            else:
                new_node = Node(word, 1, {})
                current_node.add_child(new_node)
                current_node = new_node

    print_tree(root)
