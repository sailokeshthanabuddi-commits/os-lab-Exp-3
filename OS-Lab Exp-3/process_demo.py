import os
import sys

def main():
    print("Parent PID:", os.getpid())

    try:
        pid = os.fork()
    except OSError as error:
        print("Fork failed:", error)
        return 1

    if pid == 0:
        print("Child process created:", os.getpid())
        print("Child PID:", os.getpid())
        os._exit(0)

    else:
        print("Parent PID:", os.getpid())
        try:
            child, status = os.waitpid(pid, 0)
        except OSError as error:
            print("Wait failed:", error)
            return 1

        if os.WIFEXITED(status):
            print("Child exited with status:",
                  os.WEXITSTATUS(status))
        else:
            print("Child did not exit normally")

    return 0


if __name__ == "__main__":
    sys.exit(main())