import json
from dataclasses import dataclass
from pathlib import Path

from dulwich import porcelain
from dulwich.repo import Repo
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

    def get_repos(self) -> list[Repo]:
        return [Repo(repo) for repo in self.root_repo.iterdir()]

    def validate(self) -> None:
        self.validate_branch_exists()

    def validate_branch_exists(self) -> None:
        branch_name = self.get_branch_name().encode()
        for repo in self.get_repos():
            if branch_name in porcelain.branch_remotes_list(
                repo
            ) or branch_name in porcelain.branch_list(repo):
                raise InitFeatureException(
                    f"{branch_name} is already present in {repo.path}"
                )

    def get_worktree_path(self, repo_name: str) -> Path:
        return self.root_repo.absolute().parent / self.feature_name / repo_name


def get_config_path():
    return "./src/tkit/config.json"


def update_repo(config: InitFeatureConfig) -> None:
    for repo in config.get_repos():
        repo_name = Path(repo.path).name
        print(f"Updating main repo for {repo_name}")
        porcelain.pull(repo, "origin")
        print(f"Finished updating main repo for {repo_name}")


def create_worktree(config: InitFeatureConfig):

    for repo in config.get_repos():
        repo_name = Path(repo.path).name
        print(f"Creating feature worktree for {repo_name}")
        wk_path = config.get_worktree_path(repo_name)
        porcelain.worktree_add(repo, wk_path, config.get_branch_name())
        print(f"Finished creating feature worktree for {repo_name}")


@app.command()
def init_feature(feature_name: str):
    config = InitFeatureConfig.load_config(feature_name)
    update_repo(config)
    create_worktree(config)
    print(f"Initialize feature {feature_name}")
