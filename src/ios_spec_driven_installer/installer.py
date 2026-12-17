"""
Installation logic for iOS Spec-Driven Toolkit
"""

import json
import re
import shutil
import sys
from pathlib import Path
from typing import Dict, Literal

IDEType = Literal["claude", "opencode", "trae", "agents"]


class Installer:
    """Handles installation, uninstallation, and validation of the toolkit"""

    # Lists the skills the toolkit installed, so an update can remove the
    # ones it no longer ships without touching skills the user added.
    _MANIFEST = "skills/.ios-spec-driven.json"

    # Skills shipped by releases made before the manifest existed. Removed on
    # the first update of such an install.
    _LEGACY_SKILLS = (
        "ios-app-imagery", "ios-architecture", "ios-components", "ios-debug",
        "ios-design-direction", "ios-execute", "ios-flow", "ios-logic",
        "ios-onboarding", "ios-prd", "ios-project-docs", "ios-roadmap",
        "ios-screens", "ios-spec", "ios-swiftui-architect", "ios-trace",
        "ios-ui-ux", "ios-wireframe",
        "project-docs-contract", "project-docs-design-direction",
        "project-docs-experience", "project-docs-feature-screens",
        "project-docs-flow", "project-docs-flows", "project-docs-fr",
        "project-docs-functional-requirements", "project-docs-lifecycle",
        "project-docs-overview", "project-docs-prd", "project-docs-prd-quality",
        "project-docs-quality-gates", "project-docs-review",
        "project-docs-roadmap", "project-docs-uc", "project-docs-ui",
        "project-docs-use-cases", "project-docs-ux-flows",
        "project-docs-wireframes", "project-docs-workflow",
    )

    # CLAUDE.md / AGENTS.md: only the text between these markers belongs to
    # the toolkit; everything outside them (Project facts) is the user's.
    _GUIDE_START = "<!-- ios-spec-driven:start -->"
    _GUIDE_END = "<!-- ios-spec-driven:end -->"

    def __init__(self, target_dir: Path, ide: IDEType = "claude"):
        """Initialize installer

        Args:
            target_dir: Target directory for installation
            ide: Target IDE ("claude", "opencode", "trae", or "agents")
        """
        self.target_dir = Path(target_dir).resolve()
        self.ide = ide

        # Get templates directory
        self.templates_dir = Path(__file__).parent / "templates"

        # Source paths
        self.content_dir = self.templates_dir / "content"
        self.format_dir = self.templates_dir / "formats" / ide
        # One shared guide template for CLAUDE.md / AGENTS.md; _write_guide
        # only swaps its "# AGENTS.md" title for the target file's name.
        self.guide_template = self.templates_dir / "formats" / "guide.md"

        # Target paths based on IDE
        if ide == "claude":
            self.target_config_dir = self.target_dir / ".claude"
            self.target_config_file = None
        elif ide == "opencode":
            self.target_config_dir = self.target_dir / ".opencode"
            self.target_config_file = self.target_dir / "opencode.json"
        elif ide == "agents":
            self.target_config_dir = self.target_dir / ".agents"
            self.target_config_file = self.target_dir / "agents.json"
        else:  # trae
            self.target_config_dir = self.target_dir / ".trae"
            self.target_config_file = self.target_dir / ".trae" / "trae.json"

    def is_installed(self) -> bool:
        """Check if toolkit is already installed

        Returns:
            True if toolkit is installed, False otherwise
        """
        if not self.target_config_dir.exists():
            return False

        # Check for key skill files (v3 entry-point system)
        docs_entry = (
            self.target_config_dir / "skills" / "mobile-prd" / "SKILL.md"
        )
        arch_entry = (
            self.target_config_dir / "skills" / "master-swiftui-architecture" / "SKILL.md"
        )
        recon_entry = (
            self.target_config_dir / "skills" / "project-recon" / "SKILL.md"
        )
        return (
            docs_entry.exists() and arch_entry.exists() and recon_entry.exists()
        )

    # Marker files that indicate a toolkit installation made before the
    # manifest existed, so its legacy skills can be removed safely.
    _INSTALL_MARKER_FILES = (
        "skills/mobile-trace/SKILL.md",
        "skills/ios-trace/SKILL.md",  # installs made before the mobile-* rename
        "skills/project-docs-contract/SKILL.md",  # pre-ios-spec installs
    )

    def _looks_like_existing_installation(self) -> bool:
        """Return True if target_config_dir contains toolkit marker files."""
        if not self.target_config_dir.exists():
            return False
        for rel in self._INSTALL_MARKER_FILES:
            if (self.target_config_dir / rel).exists():
                return True
        return False

    def install(self):
        """Install or update toolkit files in place

        Each shipped skill directory is replaced as a whole; skills the
        toolkit no longer ships are removed; everything else in the config
        directory (the user's own skills, agents, commands) is left alone.
        """
        # Ensure target directory exists
        self.target_dir.mkdir(parents=True, exist_ok=True)

        # Spec output lives at the project root (`spec/`, sibling of the
        # config dir) so reinstalls never touch it. One-time migration for
        # installs made before the move: carry a legacy `<config>/spec/`
        # out to `<target>/spec/`. If both exist, leave both alone.
        legacy_specs = self.target_config_dir / "spec"
        new_specs = self.target_dir / "spec"
        if legacy_specs.is_dir() and not new_specs.exists():
            shutil.move(str(legacy_specs), str(new_specs))

        # Create config directory
        self.target_config_dir.mkdir(parents=True, exist_ok=True)

        self._remove_obsolete_skills()

        # Copy content (skills)
        self._copy_content()

        self._write_manifest()

        # Apply IDE-specific format
        self._apply_format()

    def _shipped_skills(self) -> list:
        skills_dir = self.content_dir / "skills"
        if not skills_dir.exists():
            return []
        return sorted(p.name for p in skills_dir.iterdir() if p.is_dir())

    def _remove_obsolete_skills(self):
        """Remove skills a previous install shipped that this one does not."""
        manifest = self.target_config_dir / self._MANIFEST
        if manifest.is_file():
            previous = json.loads(manifest.read_text(encoding="utf-8")).get("skills", [])
        elif self._looks_like_existing_installation():
            previous = self._LEGACY_SKILLS
        else:
            previous = []

        shipped = set(self._shipped_skills())
        for name in previous:
            if name in shipped or Path(name).name != name or name in ("", ".", ".."):
                continue
            path = self.target_config_dir / "skills" / name
            if path.is_dir():
                shutil.rmtree(path)

    def _write_manifest(self):
        manifest = self.target_config_dir / self._MANIFEST
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_text(
            json.dumps({"skills": self._shipped_skills()}, indent=2) + "\n",
            encoding="utf-8",
        )

    def _write_guide(self, source: Path, target: Path):
        """Write CLAUDE.md / AGENTS.md, replacing only the toolkit block.

        - No file yet: write the whole template.
        - File with markers: replace the text between them.
        - File without markers (made before markers existed): keep its
          `## Project facts` section under the new block; a file without
          that section is the user's own, so the block goes on top of it.
        """
        template = source.read_text(encoding="utf-8").replace(
            "# AGENTS.md", f"# {target.name}", 1
        )
        start = template.index(self._GUIDE_START)
        end = template.index(self._GUIDE_END) + len(self._GUIDE_END)
        block = template[start:end]

        if not target.exists():
            target.write_text(template, encoding="utf-8")
            return

        current = target.read_text(encoding="utf-8")
        if self._GUIDE_START in current and self._GUIDE_END in current:
            cur_start = current.index(self._GUIDE_START)
            cur_end = current.index(self._GUIDE_END) + len(self._GUIDE_END)
            updated = current[:cur_start] + block + current[cur_end:]
        else:
            facts = re.search(r"^## Project facts\n.*?(?=^## |\Z)", current, re.M | re.S)
            kept = facts.group(0) if facts else current
            updated = block + "\n\n" + kept.rstrip("\n") + "\n"
        target.write_text(updated, encoding="utf-8")


    def _transform_content_file(
        self, source_file: Path, target_file: Path
    ):
        """Transform content file paths for target IDE

        Replaces {{IDE_CONFIG_DIR}} placeholder with IDE-specific directory:
        - Claude Code: .claude/
        - OpenCode: .opencode/
        - Trae: .trae/
        - Agents: .agents/

        Also handles {{{{IDE_CONFIG_DIR}}}} (escaped for Python f-strings)
        Also handles legacy .claude/ references for backward compatibility
        """
        content = source_file.read_text(encoding="utf-8")

        # Get IDE-specific directory
        ide_dir_map = {"claude": ".claude/", "opencode": ".opencode/", "trae": ".trae/", "agents": ".agents/"}
        ide_dir = ide_dir_map.get(self.ide, ".trae/")

        # Replace escaped placeholder (for Python f-strings)
        content = content.replace("{{{{IDE_CONFIG_DIR}}}}", ide_dir)

        # Replace normal placeholder
        content = content.replace("{{IDE_CONFIG_DIR}}", ide_dir)

        # Legacy: Also replace hardcoded .claude/ for backward compatibility
        if self.ide in ("opencode", "trae", "agents"):
            content = content.replace(".claude/", ".opencode/" if self.ide == "opencode" else ".agents/" if self.ide == "agents" else ".trae/")

        # Ensure parent dir exists (skills/<name>/references/ subfolder case)

        target_file.parent.mkdir(parents=True, exist_ok=True)
        target_file.write_text(content, encoding="utf-8")
        # Transformed copies are rewritten via write_text, which creates
        # mode 644 — carry the source mode over so executable scripts
        # (e.g. validate_*.py with +x) stay executable after install.
        shutil.copymode(source_file, target_file)

    def _copy_content(self):
        """Copy shared content to target directory"""
        # Copy skills (with path transformation for .md; copy other files
        # as-is so executable bits and binary content survive)
        if (self.content_dir / "skills").exists():
            skills_target = self.target_config_dir / "skills"
            skills_target.mkdir(parents=True, exist_ok=True)

            for skill_dir in (self.content_dir / "skills").iterdir():
                if not skill_dir.is_dir():
                    continue
                skill_target_dir = skills_target / skill_dir.name
                if skill_target_dir.exists():
                    shutil.rmtree(skill_target_dir)
                skill_target_dir.mkdir(parents=True, exist_ok=True)

                # Copy ALL files inside the skill (not just .md). Subdirs
                # like scripts/, agents/, evals/, references/ all carry
                # content the skill needs at runtime. .md gets placeholder
                # transformation; everything else is copied raw via
                # shutil.copy2 so executable bits (chmod +x on .sh) are
                # preserved.
                for skill_file in skill_dir.rglob("*"):
                    # Skip dotfiles anywhere in the path (.DS_Store,
                    # .gitkeep, macOS metadata) and __pycache__ bytecode —
                    # they have no value to the skill and just bloat the
                    # install. (Running a skill script from source creates
                    # __pycache__ under templates/, which must never ship.)
                    if any(
                        part.startswith(".") or part == "__pycache__"
                        for part in skill_file.relative_to(skill_dir).parts
                    ):
                        continue
                    if not skill_file.is_file():
                        continue

                    rel = skill_file.relative_to(skill_dir)
                    target_file = skill_target_dir / rel
                    target_file.parent.mkdir(parents=True, exist_ok=True)

                    if skill_file.suffix == ".md":
                        self._transform_content_file(skill_file, target_file)
                    else:
                        # Non-text or shell scripts: copy2 preserves mode,
                        # mtime, and exec bit. Safe for any file type
                        # since none of our skill assets are binary.
                        shutil.copy2(skill_file, target_file)

    def _apply_format(self):
        """Apply IDE-specific format and config files"""
        if self.ide == "claude":
            # Copy Claude-specific settings
            if (self.format_dir / "settings.json").exists():
                shutil.copy2(
                    self.format_dir / "settings.json",
                    self.target_config_dir / "settings.json",
                )

            if (self.format_dir / "settings.local.json").exists():
                shutil.copy2(
                    self.format_dir / "settings.local.json",
                    self.target_config_dir / "settings.local.json",
                )

            # Copy CLAUDE.md to project root (same level as .claude/)
            if self.guide_template.exists():
                self._write_guide(
                    self.guide_template,
                    self.target_dir / "CLAUDE.md",
                )

        elif self.ide == "opencode":
            # Copy OpenCode config
            if (self.format_dir / "opencode.json").exists():
                shutil.copy2(self.format_dir / "opencode.json", self.target_config_file)

            # Copy AGENTS.md to project root (same level as opencode.json)
            if self.guide_template.exists():
                self._write_guide(
                    self.guide_template,
                    self.target_dir / "AGENTS.md",
                )

        elif self.ide == "agents":
            # Copy Agents config (mirror opencode: config at root, AGENTS.md at root)
            if (self.format_dir / "agents.json").exists():
                shutil.copy2(self.format_dir / "agents.json", self.target_config_file)

            # Copy AGENTS.md to project root (same level as agents.json)
            if self.guide_template.exists():
                self._write_guide(
                    self.guide_template,
                    self.target_dir / "AGENTS.md",
                )

        else:  # trae
            # Copy Trae config
            if (self.format_dir / "trae.json").exists():
                shutil.copy2(self.format_dir / "trae.json", self.target_config_file)

    def _expected_installed_files(self) -> list:
        """Derive the list of expected installed files from templates.

        Walks the templates tree at runtime so adding/removing a file in
        templates/content/ automatically updates the required list — no
        manual sync needed (closes Issue C: drift between validate() and
        templates).
        """
        config_prefix_map = {"claude": ".claude", "opencode": ".opencode", "trae": ".trae", "agents": ".agents"}
        config_prefix = config_prefix_map.get(self.ide, ".trae")

        required = []

        # Skills: every file under templates/content/skills/ — .md docs AND
        # non-md assets like scripts/ (recurses into references/ subfolders).
        # Mirrors _copy_content (which ships them via copy2) and skips
        # dotfiles in both places, so the two can never drift (Issue C).
        skills_dir = self.content_dir / "skills"
        if skills_dir.exists():
            for skill_dir in sorted(skills_dir.iterdir()):
                if skill_dir.is_dir():
                    for skill_file in sorted(skill_dir.rglob("*")):
                        if not skill_file.is_file():
                            continue
                        if any(
                            part.startswith(".") or part == "__pycache__"
                            for part in skill_file.relative_to(skill_dir).parts
                        ):
                            continue
                        rel = skill_file.relative_to(skill_dir).as_posix()
                        required.append(
                            f"{config_prefix}/skills/{skill_dir.name}/{rel}"
                        )

        # Commands manifest retired (option B): no
        # templates/content/commands/*.md ships anymore; the mobile-*
        # entry points are skills and are covered by the skills glob above.

        # IDE-specific root-level files
        if self.ide == "claude":
            required.append("CLAUDE.md")
        elif self.ide == "opencode":
            required.append("opencode.json")
            required.append("AGENTS.md")
        elif self.ide == "agents":
            required.append("agents.json")
            required.append("AGENTS.md")
        else:  # trae
            required.append(".trae/trae.json")

        return required

    def validate(self) -> bool:
        """Validate installation

        Checks (1) every expected file exists, and (2) no transformed
        file still contains the un-replaced `{{IDE_CONFIG_DIR}}` token
        (catches silent transform regressions).

        The expected file list is derived at runtime from templates/content/
        and templates/formats/{ide}/, so adding/removing files in templates
        does not require updating this method.
        """
        required_files = self._expected_installed_files()

        ide_dir = {
            "claude": ".claude",
            "opencode": ".opencode",
            "trae": ".trae",
            "agents": ".agents",
        }.get(self.ide, ".trae")

        for file_path in required_files:
            full_path = self.target_dir / file_path
            if not full_path.exists():
                print(f"Missing: {file_path}")
                return False

            # Content check: make sure {{IDE_CONFIG_DIR}} was replaced
            # correctly. Skip binary files (e.g. .json we already iterate
            # above; for safety, also skip anything we can't read as text).
            try:
                if full_path.is_file():
                    text = full_path.read_text(encoding="utf-8")
                    if "{{IDE_CONFIG_DIR}}" in text:
                        print(
                            f"Transform regression: '{file_path}' still "
                            "contains unreplaced {{IDE_CONFIG_DIR}} token"
                        )
                        return False
            except (UnicodeDecodeError, OSError):
                # Binary or unreadable — skip content check
                pass

        return True

    def uninstall(self) -> list:
        """Remove only what the installer generated

        Removes the toolkit's skills (from the manifest), config files still
        identical to the template, the toolkit block of CLAUDE.md / AGENTS.md
        (the file itself only when nothing else is left), then the skills
        and config dirs if they are empty. Anything the user added stays.

        Returns:
            Generated files kept because they were changed after install.
        """
        kept = []
        skills_dir = self.target_config_dir / "skills"
        manifest = self.target_config_dir / self._MANIFEST
        if manifest.is_file():
            names = json.loads(manifest.read_text(encoding="utf-8")).get("skills", [])
            manifest.unlink()
        else:
            names = self._shipped_skills()
        for name in names:
            if Path(name).name != name or name in ("", ".", ".."):
                continue
            path = skills_dir / name
            if path.is_dir():
                shutil.rmtree(path)

        for source, target in self._config_files():
            if target.is_file():
                if target.read_bytes() == source.read_bytes():
                    target.unlink()
                else:
                    kept.append(target)

        guide = {"claude": "CLAUDE.md", "opencode": "AGENTS.md", "agents": "AGENTS.md"}.get(self.ide)
        shared_with = {"opencode": "agents", "agents": "opencode"}.get(self.ide)
        if guide and not (shared_with and Installer(self.target_dir, ide=shared_with).is_installed()):
            if not self._remove_guide(self.guide_template, self.target_dir / guide):
                kept.append(self.target_dir / guide)

        for directory in (skills_dir, self.target_config_dir):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
        return kept

    def _config_files(self) -> list:
        """(template, installed path) for each config file install writes."""
        if self.ide == "claude":
            pairs = [
                (self.format_dir / name, self.target_config_dir / name)
                for name in ("settings.json", "settings.local.json")
            ]
        else:
            pairs = [(self.format_dir / self.target_config_file.name, self.target_config_file)]
        return [(source, target) for source, target in pairs if source.is_file()]

    def _remove_guide(self, source: Path, target: Path) -> bool:
        """Remove the toolkit block; delete the file if nothing of the user's is left.

        Returns False when the file has no toolkit block and was left alone.
        """
        if not target.is_file():
            return True
        text = target.read_text(encoding="utf-8")
        if self._GUIDE_START not in text or self._GUIDE_END not in text:
            return False
        start = text.index(self._GUIDE_START)
        end = text.index(self._GUIDE_END) + len(self._GUIDE_END)
        rest = (text[:start] + text[end:]).strip()

        template = source.read_text(encoding="utf-8")
        t_start = template.index(self._GUIDE_START)
        t_end = template.index(self._GUIDE_END) + len(self._GUIDE_END)
        template_rest = (template[:t_start] + template[t_end:]).strip()

        if not rest or rest == template_rest:
            target.unlink()
        else:
            target.write_text(rest + "\n", encoding="utf-8")
        return True

    def get_installed_components(self) -> Dict[str, bool]:
        """Get status of installed components

        Returns:
            Dictionary mapping component names to installation status
        """
        return {
            "Skills": (self.target_config_dir / "skills").exists(),
            "Workflow Skills": all(
                (self.target_config_dir / "skills" / name / "SKILL.md").exists()
                for name in ("master-swiftui-architecture", "project-recon", "mobile-prd")
            ),
            "Config": (
                (self.target_config_dir / "settings.json").exists()
                if self.ide == "claude"
                else (self.target_config_file.exists() if self.target_config_file else False)
            ),
        }
