"""
Installation logic for iOS Spec-Driven Toolkit
"""

import shutil
import re
import subprocess
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, Literal

IDEType = Literal["claude", "opencode", "trae", "kiro"]


class Installer:
    """Handles installation, uninstallation, and validation of the toolkit"""

    def __init__(self, target_dir: Path, ide: IDEType = "claude", backup: bool = True):
        """Initialize installer

        Args:
            target_dir: Target directory for installation
            ide: Target IDE ("claude", "opencode", "trae", or "kiro")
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
        elif ide == "kiro":
            self.target_config_dir = self.target_dir / ".kiro"
            self.target_mcp = self.target_dir / ".kiro" / "settings" / "mcp.json"
            self.target_config_file = None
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

    def install(self):
        """Install toolkit files

        Copies content and applies IDE-specific format
        """
        self._run_agent_compatibility_preflight()

        # Ensure target directory exists
        self.target_dir.mkdir(parents=True, exist_ok=True)

        # Remove existing if present
        if self.target_config_dir.exists():
            shutil.rmtree(self.target_config_dir)

        # Create config directory
        self.target_config_dir.mkdir(parents=True, exist_ok=True)

        # Copy content (skills, agents, shared, scripts, hooks)
        self._copy_content()

        # Apply IDE-specific format
        self._apply_format()

    def _ide_dir(self) -> str:
        """Return the IDE config dir literal (e.g. ".claude/").

        Raises ValueError if `self.ide` is not one of the supported IDEs.
        Defaulting silently would mask config drift, so we fail loudly.
        """
        ide_dir_map = {"claude": ".claude/", "opencode": ".opencode/", "trae": ".trae/", "kiro": ".kiro/"}
        if self.ide not in ide_dir_map:
            raise ValueError(
                f"Unsupported IDE: {self.ide!r}. "
                f"Expected one of {sorted(ide_dir_map)}."
            )
        return ide_dir_map[self.ide]

    def _apply_ide_substitutions(self, text: str) -> str:
        """Replace `{{IDE_CONFIG_DIR}}` placeholders with the IDE-specific dir.

        Handles both the normal form and the escaped form used inside Python
        f-strings (`{{{{IDE_CONFIG_DIR}}}}`).

        Note: Hardcoded `.claude/`, `.opencode/`, `.trae/` literals are
        intentionally left untouched. Authors must use `{{IDE_CONFIG_DIR}}`
        for runtime paths; literal IDE names in template content are treated
        as documentation (e.g. cross-IDE comparison tables) and preserved.
        """
        ide_dir = self._ide_dir()
        text = text.replace("{{{{IDE_CONFIG_DIR}}}}", ide_dir)
        text = text.replace("{{IDE_CONFIG_DIR}}", ide_dir)
        return text

    def _run_agent_compatibility_preflight(self):
        """Skip preflight if no agents directory or only placeholder (agents are optional/skill-based now)."""
        agent_dir = self.content_dir / "agents"
        if not agent_dir.exists():
            return  # No agents dir = skip preflight
        
        agent_files = list(agent_dir.glob("*.md"))
        if len(agent_files) == 1 and (agent_files[0].stem == "placeholder"):
            return  # Only placeholder = skip preflight

        script_path = self.content_dir / "scripts" / "validate_agent_compatibility.py"

        if not script_path.exists():
            raise RuntimeError(
                "Missing required preflight script: "
                f"{script_path}. Cannot continue installation."
            )

        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            cwd=str(self.target_dir),
        )

        if result.returncode != 0:
            details = (result.stdout or "") + (
                "\n" + result.stderr if result.stderr else ""
            )
            raise RuntimeError(
                "Agent compatibility preflight failed. "
                "Fix agent markdown issues before installation.\n"
                f"{details.strip()}"
            )

    def _transform_content_file(self, source_file: Path, target_file: Path):
        """Transform content file paths for target IDE.

        Replaces `{{IDE_CONFIG_DIR}}` placeholder with IDE-specific directory:
        - Claude Code: .claude/
        - OpenCode: .opencode/
        - Trae: .trae/

        Also handles `{{{{IDE_CONFIG_DIR}}}}` (escaped form for Python f-strings).
        """
        content = source_file.read_text(encoding="utf-8")
        content = self._apply_ide_substitutions(content)
        target_file.write_text(content, encoding="utf-8")

    def _copy_content(self):
        """Copy shared content to target directory"""
        if self.ide == "kiro":
            self._copy_content_kiro()
            return

        # Copy skills (with path transformation)
        if (self.content_dir / "skills").exists():
            skills_target = self.target_config_dir / "skills"
            skills_target.mkdir(parents=True, exist_ok=True)

            for skill_dir in (self.content_dir / "skills").iterdir():
                if skill_dir.is_dir():
                    skill_target_dir = skills_target / skill_dir.name
                    skill_target_dir.mkdir(parents=True, exist_ok=True)

                    for skill_file in skill_dir.glob("*.md"):
                        self._transform_content_file(
                            skill_file, skill_target_dir / skill_file.name
                        )

        # Copy agents (with transformation for both IDEs)
        if (self.content_dir / "agents").exists():
            agents_target = self.target_config_dir / "agents"
            agents_target.mkdir(parents=True, exist_ok=True)

            for agent_file in (self.content_dir / "agents").glob("*.md"):
                # Transform for both Claude Code and OpenCode
                self._copy_and_transform_agent(
                    agent_file, agents_target / agent_file.name
                )

        # Copy shared guides (with path transformation)
        if (self.content_dir / "shared").exists():
            shared_target = self.target_config_dir / "shared"
            shared_target.mkdir(parents=True, exist_ok=True)

            for shared_file in (self.content_dir / "shared").glob("*.md"):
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

        # Copy commands (OpenCode custom commands)
        if (self.content_dir / "commands").exists():
            commands_target = self.target_config_dir / "commands"
            commands_target.mkdir(parents=True, exist_ok=True)

            for cmd_file in (self.content_dir / "commands").glob("*.md"):
                self._transform_content_file(cmd_file, commands_target / cmd_file.name)

        # Copy doc-templates (document templates for project-docs workflow)
        if (self.content_dir / "doc-templates").exists():
            templates_target = self.target_config_dir / "doc-templates"
            templates_target.mkdir(parents=True, exist_ok=True)

            for template_file in (self.content_dir / "doc-templates").glob("*.md"):
                self._transform_content_file(
                    template_file, templates_target / template_file.name
                )

    # -------------------------------------------------------------------------
    # Kiro IDE specific methods
    # -------------------------------------------------------------------------

    def _strip_allowed_tools(self, frontmatter: str) -> str:
        """Remove `allowed-tools:` line from YAML frontmatter.

        Kiro does not use a tools declaration in skills — it decides
        available tools automatically based on context.
        """
        return re.sub(r"^allowed-tools:.*\n?", "", frontmatter, flags=re.MULTILINE)

    def _copy_content_kiro(self):
        """Copy and transform all content for Kiro IDE.

        Kiro has a different directory layout than Claude/OpenCode/Trae:
        - skills/ — from content/skills (strip allowed-tools) + content/commands (convert)
        - steering/ — from content/shared + content/doc-templates
        - agents/ — from content/agents (transform frontmatter)
        - scripts/ — from content/scripts (copy)
        - hooks/ — JSON wrappers calling scripts in .kiro/scripts/
        """
        self._copy_skills_kiro()
        self._copy_steering_kiro()
        self._copy_agents_kiro()
        self._copy_scripts_kiro()
        self._copy_hooks_kiro()

    def _copy_skills_kiro(self):
        """Copy skills to .kiro/skills/ stripping `allowed-tools` from frontmatter.

        Also converts commands/ into skills (Kiro has no separate commands concept).
        """
        skills_target = self.target_config_dir / "skills"
        skills_target.mkdir(parents=True, exist_ok=True)

        # Copy regular skills
        if (self.content_dir / "skills").exists():
            for skill_dir in (self.content_dir / "skills").iterdir():
                if skill_dir.is_dir():
                    target_dir = skills_target / skill_dir.name
                    target_dir.mkdir(parents=True, exist_ok=True)
                    for skill_file in skill_dir.glob("*.md"):
                        self._transform_skill_kiro(skill_file, target_dir / skill_file.name)

        # Convert commands -> skills
        if (self.content_dir / "commands").exists():
            for cmd_file in (self.content_dir / "commands").glob("*.md"):
                skill_name = cmd_file.stem
                target_dir = skills_target / skill_name
                target_dir.mkdir(parents=True, exist_ok=True)
                self._transform_skill_kiro(cmd_file, target_dir / "SKILL.md")

    def _transform_skill_kiro(self, source_file: Path, target_file: Path):
        """Transform a skill/command file for Kiro: strip allowed-tools, apply placeholders."""
        content = source_file.read_text(encoding="utf-8")
        content = self._apply_ide_substitutions(content)

        # Strip allowed-tools from frontmatter
        fm_pattern = r"^---\n(.*?)\n---\n(.*)$"
        fm_match = re.match(fm_pattern, content, re.DOTALL)
        if fm_match:
            frontmatter = self._strip_allowed_tools(fm_match.group(1))
            body = fm_match.group(2)
            content = f"---\n{frontmatter}---\n{body}"

        target_file.write_text(content, encoding="utf-8")

    def _copy_steering_kiro(self):
        """Copy shared guides and doc-templates as Kiro steering files.

        Shared guides -> .kiro/steering/ with inclusion front matter.
        Doc-templates -> .kiro/steering/tpl-*.md with manual inclusion.
        """
        steering_target = self.target_config_dir / "steering"
        steering_target.mkdir(parents=True, exist_ok=True)

        # Mapping: source filename -> (target filename, inclusion, fileMatchPattern, description)
        shared_mapping = {
            "COMPONENT_FORMAT.md": ("component-format.md", "always", None,
                                    "SwiftUI component format standards"),
            "PBT_GUIDE.md": ("pbt-guide.md", "fileMatch", "**/*.swift",
                             "Property-based testing guide for Swift"),
            "PARALLEL_EXECUTION_GUIDE.md": ("parallel-execution.md", "manual", None,
                                            "Parallel task execution guide"),
            "SPEC_WORKFLOW_GUIDE.md": ("spec-workflow-guide.md", "manual", None,
                                      "Complete spec workflow reference"),
            "AGENT_COMPATIBILITY_CHECKLIST.md": ("agent-compatibility.md", "manual", None,
                                                 "Agent markdown compatibility checklist"),
        }

        # Copy shared guides
        if (self.content_dir / "shared").exists():
            for shared_file in (self.content_dir / "shared").glob("*.md"):
                mapping = shared_mapping.get(shared_file.name)
                if mapping:
                    target_name, inclusion, pattern, description = mapping
                else:
                    target_name = shared_file.stem.lower().replace("_", "-") + ".md"
                    inclusion = "manual"
                    pattern = None
                    description = f"Guide: {shared_file.stem}"

                self._wrap_as_steering(
                    shared_file,
                    steering_target / target_name,
                    inclusion=inclusion,
                    file_pattern=pattern,
                    description=description,
                )

        # Copy doc-templates as manual steering
        if (self.content_dir / "doc-templates").exists():
            for tpl_file in (self.content_dir / "doc-templates").glob("*.md"):
                target_name = "tpl-" + tpl_file.stem.lower().replace("_", "-") + ".md"
                desc = f"Template: {tpl_file.stem.replace('_', ' ')}"
                self._wrap_as_steering(
                    tpl_file,
                    steering_target / target_name,
                    inclusion="manual",
                    description=desc,
                )

    def _wrap_as_steering(self, source: Path, target: Path, *,
                          inclusion: str, file_pattern: str = None,
                          description: str = ""):
        """Wrap content file as a Kiro steering file with front matter."""
        content = source.read_text(encoding="utf-8")
        content = self._apply_ide_substitutions(content)

        # Strip existing frontmatter if present
        fm_match = re.match(r"^---\n.*?\n---\n(.*)$", content, re.DOTALL)
        if fm_match:
            content = fm_match.group(1)

        # Build steering front matter
        fm_lines = ["---", f"inclusion: {inclusion}"]
        if file_pattern:
            fm_lines.append(f'fileMatchPattern: "{file_pattern}"')
        if description:
            fm_lines.append(f"description: {description}")
        fm_lines.append("---")

        new_content = "\n".join(fm_lines) + "\n" + content
        target.write_text(new_content, encoding="utf-8")

    def _copy_agents_kiro(self):
        """Copy agents to .kiro/agents/ with Kiro frontmatter format."""
        if not (self.content_dir / "agents").exists():
            return

        agents_target = self.target_config_dir / "agents"
        agents_target.mkdir(parents=True, exist_ok=True)

        for agent_file in (self.content_dir / "agents").glob("*.md"):
            if agent_file.stem == "placeholder":
                content = agent_file.read_text(encoding="utf-8")
                content = self._apply_ide_substitutions(content)
                (agents_target / agent_file.name).write_text(content, encoding="utf-8")
                continue
            self._transform_agent_kiro(agent_file, agents_target / agent_file.name)

    def _transform_agent_kiro(self, source: Path, target: Path):
        """Transform agent frontmatter from Claude CSV tools to Kiro JSON array."""
        content = source.read_text(encoding="utf-8")

        fm_match = re.match(r"^---\n(.*?)\n---\n(.*)$", content, re.DOTALL)
        if not fm_match:
            content = self._apply_ide_substitutions(content)
            target.write_text(content, encoding="utf-8")
            return

        frontmatter = fm_match.group(1)
        body = self._apply_ide_substitutions(fm_match.group(2))

        kiro_tool_map = {
            "Read": "read", "Write": "write", "Edit": "write",
            "Task": "spec", "Grep": "read", "Glob": "read",
            "Bash": "shell", "WebSearch": "web", "WebFetch": "web",
        }

        tools_match = re.search(r"^tools:\s*(.+)$", frontmatter, re.MULTILINE)
        if tools_match:
            tools_csv = tools_match.group(1).strip()
            kiro_tools = sorted(set(
                kiro_tool_map[t.strip()]
                for t in tools_csv.split(",")
                if t.strip() in kiro_tool_map
            ))
            if kiro_tools:
                tools_json = "[" + ", ".join(f'"{t}"' for t in kiro_tools) + "]"
                frontmatter = re.sub(
                    r"^tools:\s*.+$", f"tools: {tools_json}",
                    frontmatter, flags=re.MULTILINE,
                )
            else:
                frontmatter = re.sub(r"^tools:\s*.+\n?", "", frontmatter, flags=re.MULTILINE)

        frontmatter = self._strip_allowed_tools(frontmatter)
        new_content = f"---\n{frontmatter}\n---\n{body}"
        target.write_text(new_content, encoding="utf-8")

    def _copy_scripts_kiro(self):
        """Copy scripts to .kiro/scripts/"""
        if not (self.content_dir / "scripts").exists():
            return
        scripts_target = self.target_config_dir / "scripts"
        scripts_target.mkdir(parents=True, exist_ok=True)
        for script_file in (self.content_dir / "scripts").iterdir():
            if script_file.is_file():
                self._transform_content_file(script_file, scripts_target / script_file.name)

    def _copy_hooks_kiro(self):
        """Generate Kiro JSON hook files. Python scripts live in .kiro/scripts/."""
        import json as _json

        if not (self.content_dir / "hooks").exists():
            return

        hooks_target = self.target_config_dir / "hooks"
        hooks_target.mkdir(parents=True, exist_ok=True)

        hook_definitions = {
            "update_task_status": {
                "name": "Update Task Status",
                "version": "1.0.0",
                "description": "Auto-detect changed Swift files and update task status in specs",
                "when": {"type": "fileEdited", "patterns": ["**/*.swift"]},
                "then": {"type": "runCommand", "command": "python3 .kiro/scripts/update_task_status.py"},
            },
        }

        for hook_file in (self.content_dir / "hooks").iterdir():
            if hook_file.is_file() and hook_file.suffix == ".py":
                hook_config = hook_definitions.get(hook_file.stem)
                if hook_config:
                    json_name = hook_file.stem.replace("_", "-") + ".json"
                    (hooks_target / json_name).write_text(
                        _json.dumps(hook_config, indent=2, ensure_ascii=False),
                        encoding="utf-8",
                    )

    # -------------------------------------------------------------------------
    # End Kiro IDE specific methods
    # -------------------------------------------------------------------------

    def _copy_and_transform_agent(self, source_file: Path, target_file: Path):
        """Transform agent content for target IDE.

        For Claude Code:
        - Keep tools format as-is (comma-separated)
        - Replace {{IDE_CONFIG_DIR}} with .claude/

        For OpenCode:
        - Transform tools to YAML object format
        - Replace {{IDE_CONFIG_DIR}} with .opencode/

        For Trae:
        - Keep tools format as-is
        - Replace {{IDE_CONFIG_DIR}} with .trae/
        """
        content = source_file.read_text(encoding="utf-8")

        # Extract frontmatter
        frontmatter_pattern = r"^---\n(.*?)\n---\n(.*)$"
        frontmatter_match = re.match(frontmatter_pattern, content, re.DOTALL)

        if not frontmatter_match:
            # No frontmatter, just substitute placeholders
            target_file.write_text(
                self._apply_ide_substitutions(content), encoding="utf-8"
            )
            return

        frontmatter = frontmatter_match.group(1)
        body = frontmatter_match.group(2)

        # Transform tools field ONLY for OpenCode
        if self.ide == "opencode":
            tools_pattern = r"^tools:\s*(.+)$"
            tools_match = re.search(tools_pattern, frontmatter, re.MULTILINE)

            if tools_match:
                tools_str = tools_match.group(1).strip()

                # Map Claude Code tool names to OpenCode tool names
                tool_mapping = {
                    "Read": None,  # Not needed in OpenCode (automatic)
                    "Write": "write",
                    "Edit": "edit",
                    "Task": "task",
                    "Grep": "grepSearch",
                    "Glob": "fileSearch",
                    "Bash": "bash",
                    "WebSearch": "webSearch",
                    "WebFetch": "webFetch",
                }

                # Parse tools
                tools = [t.strip() for t in tools_str.split(",")]
                opencode_tools = []

                for tool in tools:
                    if tool in tool_mapping:
                        mapped = tool_mapping[tool]
                        if mapped:  # Skip None (Read)
                            opencode_tools.append(mapped)

                # Build OpenCode tools format
                if opencode_tools:
                    tools_yaml = "tools:\n" + "\n".join(
                        f"  {tool}: true" for tool in opencode_tools
                    )
                    # Replace in frontmatter
                    frontmatter = re.sub(
                        r"^tools:\s*.+$", tools_yaml, frontmatter, flags=re.MULTILINE
                    )
                else:
                    # No mapped tools (e.g. source had only "Read", which is
                    # implicit in OpenCode). Remove the `tools:` line entirely
                    # rather than emitting `tools: {}`, which downstream
                    # validators read as an unsupported single token.
                    frontmatter = re.sub(
                        r"^tools:\s*.+\n?",
                        "",
                        frontmatter,
                        flags=re.MULTILINE,
                    )
        # Trae: keep tools format as-is (same as Claude Code)

        # Apply IDE placeholder substitutions to body
        body = self._apply_ide_substitutions(body)

        # Reconstruct file
        new_content = f"---\n{frontmatter}\n---\n{body}"
        target_file.write_text(new_content, encoding="utf-8")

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

        elif self.ide == "kiro":
            # Copy MCP config to .kiro/settings/mcp.json
            mcp_source = self.templates_dir / ".mcp.json"
            if mcp_source.exists():
                mcp_target_dir = self.target_config_dir / "settings"
                mcp_target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(mcp_source, mcp_target_dir / "mcp.json")

            # Copy AGENTS.md to project root (Kiro auto-pickup)
            if (self.format_dir / "AGENTS.md").exists():
                shutil.copy2(
                    self.format_dir / "AGENTS.md",
                    self.target_dir / "AGENTS.md",
                )

        else:  # trae
            # Copy Trae config
            if (self.format_dir / "trae.json").exists():
                shutil.copy2(self.format_dir / "trae.json", self.target_config_file)

    def validate(self) -> bool:
        """Validate installation

        Checks if all required files are present.

        Returns:
            True if validation passes, False otherwise
        """
        config_prefix_map = {"claude": ".claude", "opencode": ".opencode", "trae": ".trae", "kiro": ".kiro"}
        config_prefix = config_prefix_map.get(self.ide, ".trae")

        # Kiro has a different layout — use separate validation
        if self.ide == "kiro":
            return self._validate_kiro()

        required_files = [
            # UI/UX Analysis Workflow (skill-based, replaces agent)
            f"{config_prefix}/skills/uiux-analysis-workflow/SKILL.md",
            # Execution Skills
            f"{config_prefix}/skills/project-docs-contract/SKILL.md",
            f"{config_prefix}/skills/project-docs-lifecycle/SKILL.md",
            f"{config_prefix}/skills/project-docs-workflow/SKILL.md",
            f"{config_prefix}/skills/project-docs-quality-gates/SKILL.md",
            # Spec Skills
            f"{config_prefix}/skills/spec-creation-contract/SKILL.md",
            f"{config_prefix}/skills/spec-workflow/SKILL.md",
            f"{config_prefix}/skills/spec-requirements/SKILL.md",
            f"{config_prefix}/skills/spec-design/SKILL.md",
            f"{config_prefix}/skills/spec-tasks/SKILL.md",
            f"{config_prefix}/skills/spec-refine/SKILL.md",
            f"{config_prefix}/skills/spec-quality-gates/SKILL.md",
            # Execution Skills
            f"{config_prefix}/skills/execution-workflow/SKILL.md",
            f"{config_prefix}/skills/execution-implement/SKILL.md",
            f"{config_prefix}/skills/execution-verify/SKILL.md",
            f"{config_prefix}/skills/execution-quick/SKILL.md",
            f"{config_prefix}/skills/execution-quality-gates/SKILL.md",
            f"{config_prefix}/skills/execution-contract/SKILL.md",
            f"{config_prefix}/skills/uiux-analysis-contract/SKILL.md",
            # Per-Doc Skills
            f"{config_prefix}/skills/project-docs-prd/SKILL.md",
            f"{config_prefix}/skills/project-docs-overview/SKILL.md",
            f"{config_prefix}/skills/project-docs-uc/SKILL.md",
            f"{config_prefix}/skills/project-docs-fr/SKILL.md",
            f"{config_prefix}/skills/project-docs-wireframes/SKILL.md",
            f"{config_prefix}/skills/project-docs-flows/SKILL.md",
            f"{config_prefix}/skills/project-docs-roadmap/SKILL.md",
            f"{config_prefix}/skills/project-docs-review/SKILL.md",
            # iOS Skills
            f"{config_prefix}/skills/ios-architecture/SKILL.md",
            f"{config_prefix}/skills/ios-components/SKILL.md",
            f"{config_prefix}/skills/ios-ui-ux/SKILL.md",
            f"{config_prefix}/skills/ios-debug/SKILL.md",
            f"{config_prefix}/skills/mcp-xcode/SKILL.md",
            f"{config_prefix}/skills/mcp-figma/SKILL.md",
            # Doc Templates (Project Docs)
            f"{config_prefix}/doc-templates/PRD.md",
            f"{config_prefix}/doc-templates/Project_Overview.md",
            f"{config_prefix}/doc-templates/Use_Cases.md",
            f"{config_prefix}/doc-templates/Functional_Requirements.md",
            f"{config_prefix}/doc-templates/Wireframes.md",
            f"{config_prefix}/doc-templates/UX_Flows.md",
            f"{config_prefix}/doc-templates/Project_Implementation_Roadmap.md",
            # Doc Templates (Specs)
            f"{config_prefix}/doc-templates/spec-requirements.md",
            f"{config_prefix}/doc-templates/spec-design.md",
            f"{config_prefix}/doc-templates/spec-tasks.md",
            # Doc Templates (Execution)
            f"{config_prefix}/doc-templates/verification-report.md",
            # Scripts
            f"{config_prefix}/scripts/validate_traceability.py",
            f"{config_prefix}/scripts/validate_agent_compatibility.py",
            # Guides
            f"{config_prefix}/shared/COMPONENT_FORMAT.md",
            f"{config_prefix}/shared/PBT_GUIDE.md",
            f"{config_prefix}/shared/PARALLEL_EXECUTION_GUIDE.md",
            f"{config_prefix}/shared/SPEC_WORKFLOW_GUIDE.md",
            f"{config_prefix}/shared/AGENT_COMPATIBILITY_CHECKLIST.md",
            # Commands (OpenCode)
            f"{config_prefix}/commands/ios-project-docs.md",
            f"{config_prefix}/commands/ios-spec.md",
            f"{config_prefix}/commands/ios-execute.md",
        ]

        # Add IDE-specific config files
        if self.ide == "claude":
            required_files.append(".mcp.json")
            required_files.append("CLAUDE.md")
        elif self.ide == "opencode":
            required_files.append("opencode.json")
            required_files.append("AGENTS.md")
        else:  # trae
            required_files.append(".trae/trae.json")

        for file_path in required_files:
            full_path = self.target_dir / file_path
            if not full_path.exists():
                print(f"Missing: {file_path}")
                return False

        return True

    def _validate_kiro(self) -> bool:
        """Validate Kiro IDE installation using dynamic walk."""
        required = [
            # Key skills
            ".kiro/skills/ios-architecture/SKILL.md",
            ".kiro/skills/execution-contract/SKILL.md",
            ".kiro/skills/spec-creation-contract/SKILL.md",
            ".kiro/skills/project-docs-contract/SKILL.md",
            # Commands converted to skills
            ".kiro/skills/ios-spec/SKILL.md",
            ".kiro/skills/ios-execute/SKILL.md",
            ".kiro/skills/ios-project-docs/SKILL.md",
            # Steering
            ".kiro/steering/component-format.md",
            ".kiro/steering/pbt-guide.md",
            ".kiro/steering/spec-workflow-guide.md",
            # Templates as steering
            ".kiro/steering/tpl-prd.md",
            ".kiro/steering/tpl-spec-requirements.md",
            ".kiro/steering/tpl-spec-design.md",
            ".kiro/steering/tpl-spec-tasks.md",
            # Scripts
            ".kiro/scripts/validate_traceability.py",
            ".kiro/scripts/validate_agent_compatibility.py",
            # Hooks
            ".kiro/hooks/update-task-status.json",
            # MCP
            ".kiro/settings/mcp.json",
            # Root
            "AGENTS.md",
        ]
        for file_path in required:
            full_path = self.target_dir / file_path
            if not full_path.exists():
                print(f"Missing: {file_path}")
                return False
        return True

    def uninstall(self):
        """Remove toolkit files

        Removes:
        - Config directory (.claude/, .opencode/, or .trae/)
        - Config files (.mcp.json, opencode.json, or .trae/trae.json)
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
        elif self.ide == "trae" and self.target_config_file and self.target_config_file.exists():
            self.target_config_file.unlink()
        # kiro: MCP is inside .kiro/ which was already removed by rmtree above

        # Remove behavioral guidelines from project root
        if self.ide == "claude":
            claude_md = self.target_dir / "CLAUDE.md"
            if claude_md.exists():
                claude_md.unlink()
        elif self.ide in ("opencode", "kiro"):
            agents_md = self.target_dir / "AGENTS.md"
            if agents_md.exists():
                agents_md.unlink()
        else:
            agents_md = self.target_dir / "AGENTS.md"
            if agents_md.exists():
                agents_md.unlink()

    def get_installed_components(self) -> Dict[str, bool]:
        """Get status of installed components

        Returns:
            Dictionary mapping component names to installation status
        """
        if self.ide == "kiro":
            return {
                "Skills": (self.target_config_dir / "skills").exists(),
                "Steering": (self.target_config_dir / "steering").exists(),
                "Agents": (self.target_config_dir / "agents").exists(),
                "Scripts": (self.target_config_dir / "scripts").exists(),
                "Hooks": (self.target_config_dir / "hooks").exists(),
                "MCP Config": (self.target_config_dir / "settings" / "mcp.json").exists(),
                "Config": (self.target_dir / "AGENTS.md").exists(),
            }
        return {
            "Skills": (self.target_config_dir / "skills").exists(),
            "Agents": (self.target_config_dir / "agents").exists() if (self.content_dir / "agents").exists() else False,
            "Doc Templates": (self.target_config_dir / "doc-templates").exists(),
            "Scripts": (self.target_config_dir / "scripts").exists(),
            "Guides": (self.target_config_dir / "shared").exists(),
            "Commands": (self.target_config_dir / "commands").exists(),
            "Config": (
                self.target_mcp.exists()
                if self.ide == "claude" and self.target_mcp
                else (self.target_config_file.exists() if self.target_config_file else False)
            ),
        }
