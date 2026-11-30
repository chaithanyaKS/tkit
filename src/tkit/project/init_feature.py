from pygit2.enums import RepositoryOpenFlag
import pygit2
import json
from dataclasses import dataclass
from pathlib import Path

from typer import Typer

app = Typer()


class InitFeatureException(Exception):
    pass


@dataclass()
class InitFeatureConfig:
    root_repo: Path
    feature_prefix: str
    feature_name: str

    def __init__(self, root_repo: str, feature_name: str, feature_prefix: str) -> None:
        self.root_repo = Path(root_repo)
        self.feature_prefix = feature_prefix
        self.feature_name = feature_name

        self.validate()

    @staticmethod
    def load_config(feature_name: str) -> InitFeatureConfig:
        config_path = get_config_path()
        with open(config_path) as fp:
            config = json.load(fp)
        return InitFeatureConfig(**config, feature_name=feature_name)

    def get_branch_name(self) -> str:
        return f"{self.feature_prefix}/{self.feature_name}"

    def get_repos(self) -> list[pygit2.Repository]:
        return [
            pygit2.Repository(repo, RepositoryOpenFlag.NO_SEARCH)
            for repo in self.root_repo.iterdir()
        ]

    def validate(self) -> None:
        self.validate_branch_exists()

    def validate_branch_exists(self) -> None:
        for repo in self.get_repos():
            if repo.branches.get(self.get_branch_name()):
                raise InitFeatureException(
                    f"Branch already exits in {Path(repo.workdir).name}"
                )


def get_config_path():
    return "./src/tkit/config.json"


def update_repo(config: InitFeatureConfig) -> None:
    for repo in config.get_repos():
        pass

@app.command()
def init_feature(feature_name: str):
    config = InitFeatureConfig.load_config(feature_name)
    print(f"Initialize feature {feature_name}")
