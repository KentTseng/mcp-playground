def read_file(path):
    file = open(path, "r", encoding="utf-8")
    content = file.read()
    file.close()
    return content


def write_file(path, content):
    file = open(path, "w", encoding="utf-8")
    file.write(content)
    file.close()


def append_line(path, line):
    file = open(path, "a", encoding="utf-8")
    file.write(line + "\n")


def count_lines(path):
    return len(open(path, "r", encoding="utf-8").readlines())
