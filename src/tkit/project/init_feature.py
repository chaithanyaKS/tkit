from typer import Typer

app = Typer()

@app.command()
def init_feature():
    print("Initialize feature")
