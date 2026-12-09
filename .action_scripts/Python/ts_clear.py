"""
在部署时移除仓库中的 TypeScript (**/*.ts **/*.mts) 文件。
"""

from pathlib import Path


def remove(path: Path) -> None:
    """尝试移除 TypeScript 文件"""

    for item in path.iterdir():
        if item.name.startswith("."):
            continue

        if item.is_dir():
            remove(item)
        elif item.is_file() and item.name.endswith((".ts", ".mts")):
            item.unlink()


if __name__ == "__main__":
    remove(Path(__file__).parent.parent.parent.resolve())
