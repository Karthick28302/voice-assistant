from brain import reply
from listen import listen
from speak import speak


def main() -> None:
    while True:
        command = input("Press Enter to talk, or type q to quit: ")
        if command.strip().lower() == "q":
            break

        heard = listen()
        if not heard.strip():
            print("I didn't catch that.")
            continue

        print("You:", heard)
        answer = reply(heard)
        print("Assistant:", answer)
        speak(answer)


if __name__ == "__main__":
    main()