import subprocess

if __name__ == "__main__":
    prompts = [
        "read the contents of main.py",
        "write 'hello' to main.txt",
        "run main.py",
        "list the contents of the pkg directory",
    ]

    for prompt in prompts:
        print(prompt)
        print("---running---")
        subprocess.run(
            ["uv", "run", "main.py", prompt],
        )
        print("---completed!---")
