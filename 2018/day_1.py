import marimo

__generated_with = "0.18.4"
app = marimo.App()


@app.cell
def _(mo):
    mo.md(r"""
    Advent of Code [2018/day_1](https://adventofcode.com/2018/day/1)
    """)
    return


@app.cell
def _():
    with open("day_1_input.txt", "r") as f:
        file = f.read()
        file = file.splitlines()

    print(file)
    return


@app.cell
def _(mo):
    mo.md(r"""
    tldr: start at 0, apply all of these operations, what is resulting frequency.
    """)
    return


if __name__ == "__main__":
    app.run()
