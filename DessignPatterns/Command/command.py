from abc import ABC, abstractmethod


class TextEditor:
    def __init__(self):
        self.text = ""

    def append(self, new_text: str) -> None:
        self.text += new_text

    def delete_last(self, length: int) -> None:
        self.text = self.text[:-length]


class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        pass

    @abstractmethod
    def undo(self) -> None:
        pass


class WriteCommand(Command):
    def __init__(self, editor: TextEditor, text_to_add: str):
        self.editor = editor
        self.text_to_add = text_to_add

    def execute(self) -> None:
        self.editor.append(self.text_to_add)

    def undo(self) -> None:
        self.editor.delete_last(len(self.text_to_add))


class CommandManager:
    def __init__(self):
        self._history: list[Command] = []

    def execute_command(self, command: Command) -> None:
        command.execute()
        self._history.append(command)

    def undo_last(self) -> None:
        if self._history:
            command = self._history.pop()
            command.undo()


if __name__ == "__main__":
    editor = TextEditor()
    manager = CommandManager()

    manager.execute_command(WriteCommand(editor, "Hello, "))
    manager.execute_command(WriteCommand(editor, "World!"))
    print("Current text:", editor.text)

    manager.undo_last()
    print("After Undo:", editor.text)
