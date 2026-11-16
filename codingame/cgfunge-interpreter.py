MOVES = {
    "<": lambda x, y: (x - 1, y),
    ">": lambda x, y: (x + 1, y),
    "^": lambda x, y: (x, y - 1),
    "v": lambda x, y: (x, y + 1),
}

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


class Interpreter:
    def __init__(self, source):
        self.source = source
        self.direction = ">"
        self.x = self.y = 0
        self.stack = list()

        self.actions = {
            "S": self.skip,
            " ": self.ignore,
            "P": self.pop,
            "D": self.duplicate,
            "X": self.swap,
            "_": self.branch_horizontal,
            "|": self.branch_vertical,
            "I": self.print_integer,
            "C": self.print_character,
            **dict.fromkeys(MOVES, self.set_direction),
            **dict.fromkeys(OPERATIONS, self.operate),
            **dict.fromkeys("0123456789", self.push_digit),
        }

    def set_direction(self, c):
        self.direction = c

    def pop(self, _):
        self.stack.pop()

    def push_digit(self, c):
        self.stack.append(int(c))

    def duplicate(self, _):
        self.stack.append(self.stack[-1])

    def swap(self, _):
        a = self.stack.pop()
        b = self.stack.pop()
        self.stack.extend((a, b))

    def branch_horizontal(self, _):
        self.direction = ">" if self.stack.pop() == 0 else "<"

    def branch_vertical(self, _):
        self.direction = "v" if self.stack.pop() == 0 else "^"

    def print_integer(self, _):
        print(self.stack.pop(), end="")

    def print_character(self, _):
        print(chr(self.stack.pop()), end="")

    def advance(self):
        self.x, self.y = MOVES[self.direction](self.x, self.y)

    def skip(self, _):
        self.advance()

    def ignore(self, _):
        pass

    def operate(self, c):
        a = self.stack.pop()
        b = self.stack.pop()
        self.stack.append(OPERATIONS[c](a, b))

    def code_mode(self, c):
        if c == '"':
            return self.string_mode

        action = self.actions.get(c)
        if action is None:
            raise ValueError(f"Unexpected instruction {c} at {(self.x, self.y)}.")

        action(c)
        return self.code_mode

    def string_mode(self, c):
        if c == '"':
            return self.code_mode

        self.stack.append(ord(c))
        return self.string_mode

    def instructions(self):
        while True:
            c = self.source[self.y][self.x]

            if self.mode == self.code_mode and c == "E":
                return
            else:
                yield c

            self.advance()

    def run(self):
        self.mode = self.code_mode

        for c in self.instructions():
            self.mode = self.mode(c)


rows = int(input())
source = list()
for i in range(rows):
    line = input()
    source.append(list(line))

interpret = Interpreter(source)
interpret.run()
