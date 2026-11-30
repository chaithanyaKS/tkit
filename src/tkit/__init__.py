from typer import Typer

app = Typer()

@app.command()
def main() -> None:
    print("Hello from tkit!")

if __name__ == "__main__":
    app()
