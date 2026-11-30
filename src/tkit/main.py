from typer import Typer

from tkit.project import app as project_app

app = Typer(no_args_is_help=True)

app.add_typer(project_app, name="project")

if __name__ == "__main__":
    app()
