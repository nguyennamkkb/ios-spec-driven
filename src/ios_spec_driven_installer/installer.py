"""
Installation logic for iOS Spec-Driven Toolkit
"""

import re
import shutil
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, Literal

IDEType = Literal["claude", "opencode", "trae", "agents"]


class Installer:
    """Handles installation, uninstallation, and validation of the toolkit"""

    def __init__(self, target_dir: Path, ide: IDEType = "claude", backup: bool = True):
        """Initialize installer

        Args:
            target_dir: Target directory for installation
            ide: Target IDE ("claude", "opencode", "trae", or "agents")
            backup: Whether to backup existing files
        """
        self.target_dir = Path(target_dir).resolve()
        self.ide = ide
        self.backup_enabled = backup

        # Get templates directory
        self.templates_dir = Path(__file__).parent / "templates"

        # Source paths
        self.content_dir = self.templates_dir / "content"
        self.format_dir = self.templates_dir / "formats" / ide

        # Target paths based on IDE
        if ide == "claude":
            self.target_config_dir = self.target_dir / ".claude"
            self.target_mcp = self.target_dir / ".mcp.json"
            self.target_config_file = None
        elif ide == "opencode":
            self.target_config_dir = self.target_dir / ".opencode"
            self.target_config_file = self.target_dir / "opencode.json"
            self.target_mcp = None
        elif ide == "agents":
            self.target_config_dir = self.target_dir / ".agents"
            self.target_config_file = self.target_dir / "agents.json"
            self.target_mcp = None
        else:  # trae
            self.target_config_dir = self.target_dir / ".trae"
            self.target_config_file = self.target_dir / ".trae" / "trae.json"
            self.target_mcp = None

    def is_installed(self) -> bool:
        """Check if toolkit is already installed

        Returns:
            True if toolkit is installed, False otherwise
        """
        if not self.target_config_dir.exists():
            return False

        # Check for key skill files (3 orchestrator system)
        docs_contract = (
            self.target_config_dir / "skills" / "project-docs-contract" / "SKILL.md"
        )
        spec_contract = (
            self.target_config_dir / "skills" / "spec-creation-contract" / "SKILL.md"
        )
        exec_contract = (
            self.target_config_dir / "skills" / "execution-contract" / "SKILL.md"
        )
        return (
            docs_contract.exists() and spec_contract.exists() and exec_contract.exists()
        )

    def backup(self) -> Path:
        """Backup existing installation

        Returns:
            Path to backup directory
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = self.target_dir / f".{self.ide}.backup.{timestamp}"

        if self.target_config_dir.exists():
            shutil.copytree(self.target_config_dir, backup_dir)

        return backup_dir

    # Marker file that indicates a previous toolkit installation.
    # Used to distinguish toolkit-owned dirs from user-owned dirs of the same name.
    _INSTALL_MARKER_FILES = (
        "skills/project-docs-contract/SKILL.md",
    )

    def _looks_like_existing_installation(self) -> bool:
        """Return True if target_config_dir contains toolkit marker files.

        This is a guardrail to avoid wiping a user-owned directory of the same
        name (e.g. .opencode/, .claude/, .trae/) that was NOT created by the
        toolkit. The marker files are the same ones the installer writes, so
        if any of them are present we can be confident the dir belongs to us.
        """
        if not self.target_config_dir.exists():
            return False
        for rel in self._INSTALL_MARKER_FILES:
            if (self.target_config_dir / rel).exists():
                return True
        return False

    def install(self, force: bool = False, backup: bool = True):
        """Install toolkit files

        Copies content and applies IDE-specific format.

        Args:
            force: If True, skip marker check and overwrite any existing
                directory of the same name without confirmation. Use with
                caution — may destroy user data.
            backup: If True (default) and a config directory exists,
                copy it to a timestamped backup dir before rmtree.
                Set False to skip backup (e.g. in CI clean installs).
        """
        # Ensure target directory exists
        self.target_dir.mkdir(parents=True, exist_ok=True)

        # Spec output lives at the project root (`specs/`, sibling of the
        # config dir) so reinstalls never touch it. One-time migration for
        # installs made before the move: carry a legacy `<config>/specs/`
        # out to `<target>/specs/`. If both exist, leave both alone.
        legacy_specs = self.target_config_dir / "specs"
        new_specs = self.target_dir / "specs"
        if legacy_specs.is_dir() and not new_specs.exists():
            shutil.move(str(legacy_specs), str(new_specs))

        # Remove existing if present — with guardrails to prevent data loss.
        if self.target_config_dir.exists():
            # Backup FIRST — before any guardrail or destructive action.
            # This ensures user data is preserved even if the directory
            # was not created by this toolkit (e.g. user's own .opencode/).
            if backup:
                try:
                    self.backup()
                    # Backup successful — override force so guardrail passes.
                    # Data is safe in the backup dir, no need to refuse.
                    force = True
                except Exception as e:
                    raise RuntimeError(
                        f"Backup failed: {e}. Aborting install to preserve data. "
                        "Pass backup=False to skip (NOT recommended for interactive use)."
                    ) from e

            # Guardrail: if dir is not toolkit-owned AND force is not set,
            # refuse to delete (no backup was done, data would be lost).
            if not self._looks_like_existing_installation() and not force:
                raise RuntimeError(
                    f"Refusing to delete '{self.target_config_dir}': "
                    "directory exists but does not contain toolkit marker "
                    f"files ({', '.join(self._INSTALL_MARKER_FILES)}). "
                    "It may contain user data. "
                    "If you are sure you want to install here, pass force=True."
                )

            shutil.rmtree(self.target_config_dir)

        # Create config directory
        self.target_config_dir.mkdir(parents=True, exist_ok=True)

        # Copy content (skills, agents, shared, scripts, hooks)
        self._copy_content()

        # Apply IDE-specific format
        self._apply_format()

    def _run_agent_compatibility_preflight(self):
        """DEPRECATED: no-op retained for backward compatibility.

        Agent system was replaced by skill-based orchestration. The agents/
        directory in templates/content/ now contains only a placeholder.md.
        This method is kept as a stub so external callers (if any) don't
        break, but it does nothing.
        """
        return

    def _transform_content_file(
        self, source_file: Path, target_file: Path, kind: str = "generic"
    ):
        """Transform content file paths for target IDE

        Replaces {{IDE_CONFIG_DIR}} placeholder with IDE-specific directory:
        - Claude Code: .claude/
        - OpenCode: .opencode/
        - Trae: .trae/
        - Agents: .agents/

        Also handles {{{{IDE_CONFIG_DIR}}}} (escaped for Python f-strings)
        Also handles legacy .claude/ references for backward compatibility

        `kind` selects kind-specific frontmatter rewrites:
        - "agent": Claude Code subagent schema requires `tools:` not
          `allowed-tools:` (skills use `allowed-tools:` — do NOT rewrite
          those). Match is anchored to start-of-line so body text containing
          the literal string is left alone.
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

        # Kind-specific frontmatter rewrites
        if kind == "agent":
            # Claude Code subagent schema: `tools` not `allowed-tools`.
            # Skills use `allowed-tools` — only agent files get this rewrite.
            content = re.sub(
                r"^allowed-tools:\s*$",
                "tools:",
                content,
                count=1,
                flags=re.MULTILINE,
            )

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

        # Copy agents (agents are now optional — only placeholder.md ships.
        # Use _transform_content_file for plain content transformation, no
        # special frontmatter rewriting needed.)
        if (self.content_dir / "agents").exists():
            agents_target = self.target_config_dir / "agents"
            agents_target.mkdir(parents=True, exist_ok=True)

            for agent_file in (self.content_dir / "agents").glob("*.md"):
                self._transform_content_file(
                    agent_file,
                    agents_target / agent_file.name,
                    kind="agent",
                )

        # Copy shared guides (with path transformation)
        if (self.content_dir / "shared").exists():
            shared_target = self.target_config_dir / "shared"
            shared_target.mkdir(parents=True, exist_ok=True)

            for shared_file in (self.content_dir / "shared").iterdir():
                if shared_file.is_file():
                    self._transform_content_file(
                        shared_file, shared_target / shared_file.name
                    )

        # Copy scripts (with path transformation for Python files)
        if (self.content_dir / "scripts").exists():
            scripts_target = self.target_config_dir / "scripts"
            scripts_target.mkdir(parents=True, exist_ok=True)

            for script_file in (self.content_dir / "scripts").iterdir():
                if script_file.is_file():
                    self._transform_content_file(
                        script_file, scripts_target / script_file.name
                    )

        # Copy hooks (with path transformation for Python files)
        if (self.content_dir / "hooks").exists():
            hooks_target = self.target_config_dir / "hooks"
            hooks_target.mkdir(parents=True, exist_ok=True)

            for hook_file in (self.content_dir / "hooks").iterdir():
                if hook_file.is_file():
                    self._transform_content_file(
                        hook_file, hooks_target / hook_file.name
                    )

        # Commands directory retired (option B): the former
        # templates/content/commands/ios-*.md entry points now live as
        # skills/ios-{execute,spec,project-docs}/SKILL.md and ship via the
        # skills copy path above. No per-command copy logic remains.

        # Copy doc-templates (the execution-flow templates that stay top-level:
        # spec-requirements.md, spec-design.md, spec-tasks.md,
        # verification-report.md). The project-docs templates ship inside their
        # owning skill's references/ folder, via the skills copy above. Recurses
        # into subdirectories and preserves the relative path; ships .md and any
        # .json.template.
        if (self.content_dir / "doc-templates").exists():
            templates_target = self.target_config_dir / "doc-templates"
            templates_target.mkdir(parents=True, exist_ok=True)

            for template_file in list((self.content_dir / "doc-templates").rglob("*.md")) + \
                                  list((self.content_dir / "doc-templates").rglob("*.json.template")):
                relative = template_file.relative_to(self.content_dir / "doc-templates")
                target_path = templates_target / relative
                target_path.parent.mkdir(parents=True, exist_ok=True)
                self._transform_content_file(template_file, target_path)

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
            if (self.format_dir / "CLAUDE.md").exists():
                shutil.copy2(
                    self.format_dir / "CLAUDE.md",
                    self.target_dir / "CLAUDE.md",
                )

            # Copy MCP config
            mcp_source = self.templates_dir / ".mcp.json"
            if mcp_source.exists():
                shutil.copy2(mcp_source, self.target_mcp)

        elif self.ide == "opencode":
            # Copy OpenCode config
            if (self.format_dir / "opencode.json").exists():
                shutil.copy2(self.format_dir / "opencode.json", self.target_config_file)

            # Copy AGENTS.md to project root (same level as opencode.json)
            if (self.format_dir / "AGENTS.md").exists():
                shutil.copy2(
                    self.format_dir / "AGENTS.md",
                    self.target_dir / "AGENTS.md",
                )

        elif self.ide == "agents":
            # Copy Agents config (mirror opencode: config at root, AGENTS.md at root)
            if (self.format_dir / "agents.json").exists():
                shutil.copy2(self.format_dir / "agents.json", self.target_config_file)

            # Copy AGENTS.md to project root (same level as agents.json)
            if (self.format_dir / "AGENTS.md").exists():
                shutil.copy2(
                    self.format_dir / "AGENTS.md",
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

        # Doc templates: every templates/content/doc-templates/**/*.md AND
        # **/*.json.template (mirrors _copy_content, which ships both).
        templates_dir = self.content_dir / "doc-templates"
        if templates_dir.exists():
            doc_files = list(sorted(templates_dir.rglob("*.md"))) + \
                list(sorted(templates_dir.rglob("*.json.template")))
            for tmpl in doc_files:
                relative = tmpl.relative_to(templates_dir)
                required.append(f"{config_prefix}/doc-templates/{relative.as_posix()}")

        # Scripts: every file in templates/content/scripts/
        scripts_dir = self.content_dir / "scripts"
        if scripts_dir.exists():
            for script in sorted(scripts_dir.iterdir()):
                if script.is_file():
                    required.append(f"{config_prefix}/scripts/{script.name}")

        # Shared: every file in templates/content/shared/ (handles .md + .json
        # and any future file types automatically).
        shared_dir = self.content_dir / "shared"
        if shared_dir.exists():
            for f in sorted(shared_dir.iterdir()):
                if f.is_file():
                    required.append(f"{config_prefix}/shared/{f.name}")

        # Hooks: every file in templates/content/hooks/ (mirrors
        # _copy_content — without this, validate() passes even when hooks/
        # is deleted).
        hooks_dir = self.content_dir / "hooks"
        if hooks_dir.exists():
            for hook in sorted(hooks_dir.iterdir()):
                if hook.is_file():
                    required.append(f"{config_prefix}/hooks/{hook.name}")

        # Commands manifest retired (option B): no
        # templates/content/commands/*.md ships anymore; the ios-*
        # entry points are skills and are covered by the skills glob above.

        # IDE-specific root-level files
        if self.ide == "claude":
            required.append(".mcp.json")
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

    def uninstall(self):
        """Remove toolkit files

        Removes:
        - Config directory (.claude/, .opencode/, .agents/, or .trae/)
        - Config files (.mcp.json, opencode.json, agents.json, or .trae/trae.json)
        - Behavioral guidelines (CLAUDE.md or AGENTS.md)
        """
        # Remove config directory
        if self.target_config_dir.exists():
            shutil.rmtree(self.target_config_dir)

        # Remove config files
        if self.ide == "claude" and self.target_mcp and self.target_mcp.exists():
            self.target_mcp.unlink()
        elif self.ide == "opencode" and self.target_config_file and self.target_config_file.exists():
            self.target_config_file.unlink()
        elif self.ide == "agents" and self.target_config_file and self.target_config_file.exists():
            self.target_config_file.unlink()
        elif self.ide == "trae" and self.target_config_file and self.target_config_file.exists():
            self.target_config_file.unlink()

        # Remove behavioral guidelines from project root
        if self.ide == "claude":
            claude_md = self.target_dir / "CLAUDE.md"
            if claude_md.exists():
                claude_md.unlink()
        elif self.ide in ("opencode", "agents"):
            agents_md = self.target_dir / "AGENTS.md"
            if agents_md.exists():
                agents_md.unlink()

    def get_installed_components(self) -> Dict[str, bool]:
        """Get status of installed components

        Returns:
            Dictionary mapping component names to installation status
        """
        return {
            "Skills": (self.target_config_dir / "skills").exists(),
            "Agents": (self.target_config_dir / "agents").exists() if (self.content_dir / "agents").exists() else False,
            "Doc Templates": (self.target_config_dir / "doc-templates").exists(),
            "Scripts": (self.target_config_dir / "scripts").exists(),
            "Guides": (self.target_config_dir / "shared").exists(),
            "Workflow Skills": all(
                (self.target_config_dir / "skills" / name / "SKILL.md").exists()
                for name in ("ios-execute", "ios-spec", "ios-project-docs")
            ),
            "Config": (
                self.target_mcp.exists()
                if self.ide == "claude" and self.target_mcp
                else (self.target_config_file.exists() if self.target_config_file else False)
            ),
        }
