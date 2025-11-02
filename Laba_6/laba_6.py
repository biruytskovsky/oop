from v_keyboard import VirtualKeyboard
from commands import PrintCharCommand

def main():
    keyboard = VirtualKeyboard()

    if not keyboard.load_state():
        print("No saved state found, using defaults")
    else:
        print("Keyboard state loaded")
        print(f"Current text: {PrintCharCommand.text}")

    with open("keyboard_log.txt", "w") as log_file:

        def print_and_log(message: str):
            print(message)
            log_file.write(message + "\n")

        keys_to_press = [
            "a", "b", "c",
            "undo", "undo", "redo",
            "ctrl++", "ctrl+-", "ctrl+p",
            "d", "undo", "undo"
        ]

        for key in keys_to_press:
            result = keyboard.press_key(key)
            print_and_log(result)

        keyboard.save_state()
        print_and_log("Keyboard state saved")


if __name__ == "__main__":
    main()