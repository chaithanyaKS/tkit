from typer import Typer

from tkit.project.init_feature import app as init_feature_app

app = Typer(no_args_is_help=True)

app.add_typer(init_feature_app)
