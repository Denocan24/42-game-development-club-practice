def output(heights, filename = "output.txt"):
    with open(filename, "w", encoding="utf-8") as file:
        for height in heights:
            file.write(f"{height:.2f}\n")