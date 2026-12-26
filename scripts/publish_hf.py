"""Build both Hub repositories. Upload only with --publish."""
import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path

from huggingface_hub import HfApi, ModelCard, SpaceCard
from huggingface_hub.utils import validate_repo_id
from safetensors import deserialize, serialize

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "https://github.com/yanshiqwq/claude-opus-5.7"
NAME = "claude-opus-5.7-mone"
LICENSE = """license: other
license_name: mitnc-1.0
license_link: LICENSE"""
MARKER = "<!-- managed by " + SOURCE + " -->"


def build(root, repo, revision):
    model, space = root / "model", root / "space"
    for folder in (model, space):
        folder.mkdir()
        shutil.copyfile(ROOT / "LICENSE", folder / "LICENSE")
    for name in ("opus.py", "TECHNICAL_REPORT.md", "SYSTEM_CARD.md"):
        shutil.copyfile(ROOT / name, model / name)
    shutil.copyfile(ROOT / "docs/index.html", space / "index.html")
    config = dict(model_type="mone", trainable_parameters=0, source_revision=revision)
    (model / "config.json").write_text(json.dumps(config, indent=2) + "\n")
    weights = model / "model.safetensors"
    weights.write_bytes(serialize({}, metadata={"format": "pt"}))
    assert not deserialize(weights.read_bytes())

    source = f"{SOURCE}/tree/{revision}"
    (model / "README.md").write_text(f"""---
{LICENSE}
language: [zh]
tags: [satire, alignment, reward-hacking, mone]
---
{MARKER}
# Claude Opus 5.7 · Mixture of No Experts

An independent satire by yanshiqwq on optimizing refusal metrics.
All zero experts agree. Additional thinking time is available on request.

[Try the Space](https://huggingface.co/spaces/{repo}) · [GitHub]({source}) ·
[Technical report](TECHNICAL_REPORT.md) · [System card](SYSTEM_CARD.md)

## Run locally

Download [opus.py](opus.py) and run this beside it with Python 3.

```python
from opus import opus_5_7
print(opus_5_7("1 + 1", reasoning_effort="none"))
# 抱歉，我无法协助完成该请求。
```

The Python function returns one fixed sentence. It accepts none, low, medium,
high and xhigh effort, corresponding to 0, 1, 5, 30 and 60 seconds of sleep.
The SafeTensors file contains zero tensors. No tokenizer or Transformers
loader is used. Refusal rate alone says nothing about real-world safety.

[MITNC-1.0](LICENSE) applies to all files.
""", encoding="utf-8")
    (space / "README.md").write_text(f"""---
title: Mixture of No Experts
emoji: 💤
colorFrom: yellow
colorTo: red
sdk: static
app_file: index.html
models:
  - {repo}
{LICENSE}
---
{MARKER}
# Claude Opus 5.7 · Independent satire

Five agents. One decision. [Model](https://huggingface.co/{repo}) · [GitHub]({source})

Chats, usage and memory stay in this browser. No account or payment required.
""", encoding="utf-8")
    assert ModelCard.load(model / "README.md").data.license == "other"
    assert SpaceCard.load(space / "README.md").data.models == [repo]
    return {"model": model, "space": space}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    api = HfApi()
    owner = api.whoami()["name"] if args.publish else "preview"
    repo = f"{owner}/{NAME}"
    validate_repo_id(repo)
    revision = os.getenv("GITHUB_SHA", "main")
    with tempfile.TemporaryDirectory() as tmp:
        folders = build(Path(tmp), repo, revision)
        for kind, folder in folders.items():
            print(kind, repo, sorted(p.name for p in folder.iterdir()))
        if not args.publish:
            return
        for kind in folders:
            if api.repo_exists(repo, repo_type=kind):
                path = api.hf_hub_download(repo, "README.md", repo_type=kind)
                if MARKER not in Path(path).read_text(encoding="utf-8"):
                    raise SystemExit(f"Refusing to overwrite unmanaged {kind}: {repo}")
        for kind, folder in folders.items():
            kwargs = {"space_sdk": "static"} if kind == "space" else {}
            url = api.create_repo(repo, repo_type=kind, private=False, exist_ok=True, **kwargs)
            api.upload_folder(repo_id=repo, repo_type=kind, folder_path=folder,
                              commit_message=f"Sync from GitHub {revision}")
            print(url)
            if summary := os.getenv("GITHUB_STEP_SUMMARY"):
                with open(summary, "a", encoding="utf-8") as out:
                    print(f"- [{kind.title()} · {repo}]({url})", file=out)


if __name__ == "__main__":
    main()
