"""Link the three manual skills into a standalone project, without global changes."""

import argparse
import os
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1]
MODES = ("low", "mid", "high")


def links(project, client):
    for mode in MODES:
        name = f"harnessia-develop-{mode}"
        skill = SOURCE / "skills" / name
        if not (skill / "SKILL.md").is_file():
            raise SystemExit(f"Missing skill: {skill}")
        if client in ("claude", "both"):
            yield project / ".claude/skills" / name, skill
        if client in ("opencode", "both"):
            yield project / ".opencode/skills" / name, skill
            command = SOURCE / "adapters/opencode" / f"{name}.md"
            if not command.is_file():
                raise SystemExit(f"Missing command: {command}")
            yield project / ".opencode/commands" / command.name, command


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("link", "check", "unlink"))
    parser.add_argument("project", type=Path, help="Existing project root")
    parser.add_argument("--client", choices=("opencode", "claude", "both"), required=True)
    args = parser.parse_args()
    project = args.project.expanduser().resolve(strict=True)
    if not project.is_dir() or project.is_relative_to(SOURCE):
        parser.error("Choose an existing project outside the skills repository")
    if (project / "SPACE.md").exists():
        parser.error("Use the Space's capability selection and preparation instead")

    pending = []
    for target, source in links(project, args.client):
        for directory in (target.parent.parent, target.parent):
            if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
                parser.error(f"Unsafe directory: {directory}")
            if (directory / ".harnessia-generated").exists():
                parser.error(f"Managed directory: {directory}")
        relative = os.path.relpath(source, target.parent)
        if target.is_symlink():
            if os.readlink(target) != relative:
                parser.error(f"Link belongs to another installation: {target}")
            if args.action == "unlink":
                pending.append((target, relative))
        elif target.exists():
            parser.error(f"Will not overwrite: {target}")
        elif args.action == "check":
            parser.error(f"Missing link: {target}")
        elif args.action == "link":
            pending.append((target, relative))

    # Validate all targets before creating or removing the first link.
    for target, relative in pending:
        if args.action == "link":
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to(relative)
        elif target.is_symlink() and os.readlink(target) == relative:
            target.unlink()
    print(f"{args.client}: {args.action} OK ({len(pending)} links changed)")


if __name__ == "__main__":
    main()
