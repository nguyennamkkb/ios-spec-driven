#!/usr/bin/env python3
"""
iOS Spec-Driven Toolkit CLI
"""

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from pathlib import Path
from .installer import Installer
import importlib.metadata

console = Console()

# Get version from package metadata
try:
    __version__ = importlib.metadata.version("ios-spec-driven-installer")
except importlib.metadata.PackageNotFoundError:
    __version__ = "unknown"


@click.group()
@click.version_option(version=__version__)
def main():
    """iOS Spec-Driven Development Toolkit Installer

    Install the complete toolkit for spec-driven iOS development.

    Examples:
        ios-spec-driven install
        ios-spec-driven install /path/to/project
        ios-spec-driven status
        ios-spec-driven uninstall
    """
    pass


@main.command()
@click.argument("target_dir", type=click.Path(), default=".")
@click.option(
    "--ide",
    type=click.Choice(["claude", "opencode"]),
    help="Target IDE (claude or opencode)",
)
@click.option("--no-backup", is_flag=True, help="Skip backup of existing files")
@click.option("--force", is_flag=True, help="Force overwrite without confirmation")
def install(target_dir, ide, no_backup, force):
    """Install the toolkit to TARGET_DIR (default: current directory)

    This will install:
    - Skills (7 specialized skills)
    - Agents (7 workflow agents)
    - Scripts (validation tools)
    - Guides (component format, PBT, parallel execution)
    - Config (IDE-specific configuration)

    Examples:
        ios-spec-driven install
        ios-spec-driven install --ide claude
        ios-spec-driven install --ide opencode
        ios-spec-driven install ~/MyiOSApp
        ios-spec-driven install --no-backup
    """

    console.print(
        Panel.fit(
            "[bold blue]🚀 iOS Spec-Driven Toolkit Installer[/bold blue]\n"
            f"[dim]Version {__version__}[/dim]",
            border_style="blue",
        )
    )

    # Interactive IDE selection if not provided
    if not ide:
        console.print("\n[bold cyan]? Select target IDE:[/bold cyan]")
        console.print("  [1] Claude Code")
        console.print("  [2] OpenCode")

        choice = click.prompt(
            "\nEnter your choice", type=click.IntRange(1, 2), default=1
        )
        ide = "claude" if choice == 1 else "opencode"
        console.print(f"\n[green]✓[/green] Selected: {ide.title()}\n")

    target_path = Path(target_dir).resolve()
    installer = Installer(target_path, ide=ide, backup=not no_backup)

    try:
        # Check if already installed
        if installer.is_installed() and not force:
            console.print(
                f"\n[yellow]⚠️  Toolkit already installed in:[/yellow] {target_path}"
            )
            if not click.confirm("Overwrite existing installation?", default=False):
                console.print("[yellow]Installation cancelled[/yellow]")
                return

        # Install
        console.print(f"\n[cyan]Installing to:[/cyan] {target_path}\n")

        with console.status("[bold green]Installing...") as status:
            # Backup
            if not no_backup and installer.is_installed():
                status.update("[bold yellow]📦 Backing up existing files...")
                backup_path = installer.backup()
                console.print(
                    f"[green]✓[/green] Backup created: [dim]{backup_path.name}[/dim]"
                )

            # Copy files
            status.update("[bold green]📂 Copying files...")
            installer.install()
            console.print("[green]✓[/green] Files copied")

            # Validate
            status.update("[bold green]🔍 Validating installation...")
            if installer.validate():
                console.print("[green]✓[/green] Validation passed")
            else:
                console.print("[red]✗[/red] Validation failed")
                console.print(
                    "\n[red]Installation incomplete. Please check the error messages above.[/red]"
                )
                return

        # Success message
        console.print("\n[bold green]✅ Installation complete![/bold green]\n")

        # Show what was installed
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("Component", style="cyan")
        table.add_column("Status", justify="center")

        components = installer.get_installed_components()
        for name, installed in components.items():
            status_icon = "[green]✓[/green]" if installed else "[red]✗[/red]"
            table.add_row(name, status_icon)

        console.print(table)

        # Next steps
        console.print("\n[cyan]Next steps:[/cyan]")
        console.print("1. Open your project")
        console.print("2. See README.md for more examples")
        console.print(
            f"3. Documentation: [link]https://github.com/nguyennamkkb/ios-spec-driven[/link]\n"
        )

    except Exception as e:
        console.print(f"\n[bold red]❌ Installation failed:[/bold red] {e}")
        import traceback

        console.print(f"[dim]{traceback.format_exc()}[/dim]")
        raise click.Abort()


@main.command()
@click.argument("target_dir", type=click.Path(), default=".")
@click.option(
    "--ide",
    type=click.Choice(["claude", "opencode"]),
    default="claude",
    help="Target IDE",
)
@click.option("--force", is_flag=True, help="Force uninstall without confirmation")
def uninstall(target_dir, ide, force):
    """Uninstall the toolkit from TARGET_DIR

    This will remove:
    - .claude/ directory (skills, agents, scripts, guides)
    - .mcp.json file

    Examples:
        ios-spec-driven uninstall
        ios-spec-driven uninstall ~/MyiOSApp
        ios-spec-driven uninstall --force
    """

    console.print("[bold red]🗑️  iOS Spec-Driven Toolkit Uninstaller[/bold red]\n")

    target_path = Path(target_dir).resolve()
    installer = Installer(target_path, ide=ide)

    if not installer.is_installed():
        console.print(f"[yellow]Toolkit is not installed in:[/yellow] {target_path}")
        return

    if not force:
        console.print(
            f"[yellow]This will remove the toolkit from:[/yellow] {target_path}\n"
        )
        if not click.confirm("Are you sure?", default=False):
            console.print("[yellow]Uninstall cancelled[/yellow]")
            return

    try:
        with console.status("[bold red]Removing files..."):
            installer.uninstall()

        console.print("\n[green]✅ Uninstall complete![/green]")
        console.print(f"[dim]Removed from: {target_path}[/dim]\n")

    except Exception as e:
        console.print(f"\n[bold red]❌ Uninstall failed:[/bold red] {e}")
        raise click.Abort()


@main.command()
@click.argument("target_dir", type=click.Path(), default=".")
@click.option(
    "--ide",
    type=click.Choice(["claude", "opencode"]),
    default="claude",
    help="Target IDE",
)
def status(target_dir, ide):
    """Check installation status in TARGET_DIR

    Shows which components are installed and their status.

    Examples:
        ios-spec-driven status
        ios-spec-driven status ~/MyiOSApp
    """

    target_path = Path(target_dir).resolve()
    installer = Installer(target_path, ide=ide)

    console.print(f"\n[cyan]Checking installation in:[/cyan] {target_path}")
    console.print(f"[dim]IDE: {ide.title()}[/dim]\n")

    if installer.is_installed():
        console.print("[green]✓[/green] Toolkit is installed\n")

        # Show components
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("Component", style="cyan")
        table.add_column("Status", justify="center")
        table.add_column("Details", style="dim")

        components = installer.get_installed_components()
        details = {
            "Skills": "7 specialized skills",
            "Agents": "7 workflow agents",
            "Scripts": "Validation tools",
            "Guides": "Component format, PBT, parallel execution",
            "MCP Config": "Xcode + Figma integration",
        }

        for name, installed in components.items():
            status_icon = "[green]✓[/green]" if installed else "[red]✗[/red]"
            detail = details.get(name, "")
            table.add_row(name, status_icon, detail)

        console.print(table)

        # Version info
        config_dir = ".claude" if ide == "claude" else ".opencode"
        console.print(f"\n[dim]Version: {__version__}[/dim]")
        console.print(f"[dim]IDE: {ide.title()}[/dim]")
        console.print(f"[dim]Location: {target_path / config_dir}[/dim]\n")

    else:
        console.print("[yellow]✗[/yellow] Toolkit is not installed\n")
        console.print("[cyan]To install, run:[/cyan]")
        console.print(f"  ios-spec-driven install {target_path}\n")


@main.command()
def info():
    """Show toolkit information and documentation links

    Displays version, components, and useful links.
    """

    console.print(
        Panel.fit(
            "[bold blue]iOS Spec-Driven Development Toolkit[/bold blue]\n"
            f"[dim]Version {__version__}[/dim]",
            border_style="blue",
        )
    )

    console.print("\n[bold cyan]Components:[/bold cyan]")
    console.print("• 7+ Skills (spec-flow, ios-architecture, ios-components, ...)")
    console.print(
        "• 7 Agents (spec-creator-requirements, spec-creator-design, spec-creator-tasks, executor-implement, ...)"
    )
    console.print("• Validation scripts (traceability checker)")
    console.print("• Guides (component format, PBT, parallel execution)")
    console.print("• MCP config (Xcode + Figma integration)")

    console.print("\n[bold cyan]Features:[/bold cyan]")
    console.print(
        "• Complete traceability chain (US → AC → Design → Property → Task → Code)"
    )
    console.print("• Feature-based organization")
    console.print("• Checkpoint gates with user confirmation")
    console.print("• Error recovery patterns")
    console.print("• Property-based testing with SwiftCheck")
    console.print("• Parallel task execution (experimental)")

    console.print("\n[bold cyan]Links:[/bold cyan]")
    console.print(
        "• Repository: [link]https://github.com/nguyennamkkb/ios-spec-driven[/link]"
    )
    console.print(
        "• Documentation: [link]https://github.com/nguyennamkkb/ios-spec-driven#readme[/link]"
    )
    console.print(
        "• Issues: [link]https://github.com/nguyennamkkb/ios-spec-driven/issues[/link]"
    )

    console.print("\n[bold cyan]Quick Start:[/bold cyan]")
    console.print("1. Install: [bold]ios-spec-driven install[/bold]")
    console.print("2. Open project in Claude Code")
    console.print("3. Try: [bold]'Create spec for login feature'[/bold]\n")


@main.command(name="project-docs")
@click.argument("project_name", required=True)
@click.argument("target_dir", type=click.Path(), default=".")
@click.option(
    "--ide",
    type=click.Choice(["claude", "opencode"]),
    default="claude",
    help="Target IDE",
)
@click.option(
    "--mode",
    type=click.Choice(["fast", "strict"]),
    default="fast",
    help="Execution mode (fast = concise, strict = detailed review)",
)
def project_docs(project_name, target_dir, ide, mode):
    """Invoke project-docs-orchestrator to create project documentation

    Creates a complete documentation set:
    - PRD.md (Product Requirements Document)
    - Project_Overview.md
    - Use_Cases.md
    - Functional_Requirements.md
    - Wireframes.md
    - UX_Flows.md

    This command generates the instruction to invoke the orchestrator
    in your IDE. The orchestrator will guide you through document creation.

    Examples:
        ios-spec-driven project-docs MyApp
        ios-spec-driven project-docs MyApp --mode strict
        ios-spec-driven project-docs MyApp ~/Projects/MyApp --ide opencode
    """
    target_path = Path(target_dir).resolve()
    installer = Installer(target_path, ide=ide)

    # Validate toolkit is installed
    if not installer.is_installed():
        console.print(f"[red]✗[/red] Toolkit is not installed in: {target_path}")
        console.print("\n[cyan]To install, run:[/cyan]")
        console.print(f"  ios-spec-driven install {target_path}\n")
        raise click.Abort()

    config_dir = ".claude" if ide == "claude" else ".opencode"
    specs_dir = target_path / config_dir / "specs" / project_name

    console.print(
        Panel.fit(
            f"[bold blue]📋 Project Docs Orchestrator[/bold blue]\n"
            f"[dim]Project: {project_name}[/dim]\n"
            f"[dim]Mode: {mode}[/dim]\n"
            f"[dim]IDE: {ide.title()}[/dim]",
            border_style="blue",
        )
    )

    # Generate instruction prompt for IDE
    instruction = f"""Create full project documentation for {project_name}.

Mode: {mode}

This will create:
1. PRD.md - Market research, competitors, product strategy, MVP scope
2. Project_Overview.md - High-level vision and architecture
3. Use_Cases.md - User stories and scenarios
4. Functional_Requirements.md - Detailed feature specifications
5. Wireframes.md - UI mockups and screen layouts
6. UX_Flows.md - User journey diagrams

Output directory: {specs_dir}

To start: Type "@project-docs-orchestrator" in your IDE and paste this instruction."""

    console.print("\n[bold cyan]📝 Instruction for IDE:[/bold cyan]\n")
    console.print(Panel(instruction, border_style="cyan"))

    console.print(
        "\n[bold green]✓[/bold green] Copy the instruction above and paste it"
    )
    console.print("into your IDE to invoke the project-docs-orchestrator.\n")

    console.print("[dim]Note: The orchestrator will create documents in:[/dim]")
    console.print(f"  {specs_dir}\n")


@main.command(name="spec")
@click.argument("feature_name", required=True)
@click.argument("target_dir", type=click.Path(), default=".")
@click.option(
    "--ide",
    type=click.Choice(["claude", "opencode"]),
    default="claude",
    help="Target IDE",
)
@click.option(
    "--project-name",
    "-p",
    help="Project name (auto-detected from specs directory if not provided)",
)
def spec(feature_name, target_dir, ide, project_name):
    """Invoke spec-orchestrator to create feature specification

    Creates a complete feature spec:
    - requirements.md - User stories and acceptance criteria
    - design.md - Technical architecture and decisions
    - tasks.md - Implementation checklist with dependencies
    - spec-state.json - Workflow state tracking

    Prerequisites:
    - Project docs must exist in {config_dir}/specs/[project-name]/
    - Run 'ios-spec-driven project-docs' first if needed

    Examples:
        ios-spec-driven spec user-authentication
        ios-spec-driven spec user-authentication --project-name MyApp
        ios-spec-driven spec dark-mode ~/Projects/MyApp --ide opencode
    """
    target_path = Path(target_dir).resolve()
    installer = Installer(target_path, ide=ide)

    # Validate toolkit is installed
    if not installer.is_installed():
        console.print(f"[red]✗[/red] Toolkit is not installed in: {target_path}")
        console.print("\n[cyan]To install, run:[/cyan]")
        console.print(f"  ios-spec-driven install {target_path}\n")
        raise click.Abort()

    config_dir = ".claude" if ide == "claude" else ".opencode"

    # Auto-detect project name from specs directory
    if not project_name:
        specs_base = target_path / config_dir / "specs"
        if specs_base.exists():
            # Find the most recent or only project
            projects = [d.name for d in specs_base.iterdir() if d.is_dir()]
            if len(projects) == 1:
                project_name = projects[0]
            elif len(projects) > 1:
                console.print(
                    f"\n[yellow]⚠️  Multiple projects found. Please specify with --project-name:[/yellow]"
                )
                for p in projects:
                    console.print(f"  - {p}")
                console.print()
                raise click.Abort()
            else:
                console.print(
                    f"[red]✗[/red] No project docs found. Run 'ios-spec-driven project-docs' first.\n"
                )
                raise click.Abort()
        else:
            console.print(
                f"[red]✗[/red] No specs directory found. Run 'ios-spec-driven project-docs' first.\n"
            )
            raise click.Abort()

    project_specs_dir = target_path / config_dir / "specs" / project_name
    feature_specs_dir = target_path / config_dir / "specs" / feature_name

    # Check project docs exist
    required_docs = [
        "PRD.md",
        "Project_Overview.md",
        "Use_Cases.md",
        "Functional_Requirements.md",
    ]
    missing = [doc for doc in required_docs if not (project_specs_dir / doc).exists()]
    if missing:
        console.print(
            f"[yellow]⚠️  Missing project docs: {', '.join(missing)}[/yellow]\n"
        )
        console.print(
            "[cyan]Run 'ios-spec-driven project-docs' first to create project documentation.\n"
        )
        raise click.Abort()

    console.print(
        Panel.fit(
            f"[bold blue]📐 Spec Orchestrator[/bold blue]\n"
            f"[dim]Feature: {feature_name}[/dim]\n"
            f"[dim]Project: {project_name}[/dim]\n"
            f"[dim]IDE: {ide.title()}[/dim]",
            border_style="blue",
        )
    )

    # Generate instruction prompt for IDE
    instruction = f"""Create spec for {feature_name} feature.

Project context: {project_name}
Project docs location: {project_specs_dir}

This will create:
1. requirements.md - User stories and acceptance criteria (traced to FR/UC)
2. design.md - Technical architecture and decisions
3. tasks.md - Implementation checklist with dependencies
4. spec-state.json - Workflow state tracking

Output directory: {feature_specs_dir}

The orchestrator will read project docs to extract relevant FR/UC IDs.

To start: Type "@spec-orchestrator" in your IDE and paste this instruction."""

    console.print("\n[bold cyan]📝 Instruction for IDE:[/bold cyan]\n")
    console.print(Panel(instruction, border_style="cyan"))

    console.print(
        "\n[bold green]✓[/bold green] Copy the instruction above and paste it"
    )
    console.print("into your IDE to invoke the spec-orchestrator.\n")

    console.print(f"[dim]Feature spec will be created in:[/dim]")
    console.print(f"  {feature_specs_dir}\n")


@main.command(name="execute")
@click.argument("feature_name", required=True)
@click.argument("target_dir", type=click.Path(), default=".")
@click.option(
    "--ide",
    type=click.Choice(["claude", "opencode"]),
    default="claude",
    help="Target IDE",
)
@click.option(
    "--mode",
    type=click.Choice(["autopilot", "manual"]),
    default="manual",
    help="Execution mode (autopilot = continuous, manual = step-by-step)",
)
def execute(feature_name, target_dir, ide, mode):
    """Invoke execution-orchestrator to implement feature spec

    Executes an approved feature specification:
    - Implements tasks from tasks.md
    - Runs phase gates (build, test, traceability)
    - Handles refinement loops if needed
    - Verifies implementation against specs

    Prerequisites:
    - Spec must be complete (requirements + design + tasks approved)
    - spec-state.json must show stage = approved_tasks

    Examples:
        ios-spec-driven execute user-authentication
        ios-spec-driven execute user-authentication --mode autopilot
        ios-spec-driven execute dark-mode ~/Projects/MyApp --ide opencode
    """
    target_path = Path(target_dir).resolve()
    installer = Installer(target_path, ide=ide)

    # Validate toolkit is installed
    if not installer.is_installed():
        console.print(f"[red]✗[/red] Toolkit is not installed in: {target_path}")
        console.print("\n[cyan]To install, run:[/cyan]")
        console.print(f"  ios-spec-driven install {target_path}\n")
        raise click.Abort()

    config_dir = ".claude" if ide == "claude" else ".opencode"
    feature_specs_dir = target_path / config_dir / "specs" / feature_name

    # Check spec exists
    spec_state_file = feature_specs_dir / "spec-state.json"
    if not spec_state_file.exists():
        console.print(f"[red]✗[/red] Spec not found: {feature_name}\n")
        console.print("[cyan]Create spec first with:[/cyan]")
        console.print(f"  ios-spec-driven spec {feature_name}\n")
        raise click.Abort()

    # Check spec is ready (approved_tasks stage)
    import json

    try:
        with open(spec_state_file) as f:
            spec_state = json.load(f)
        stage = spec_state.get("stage", "unknown")
        if stage != "approved_tasks":
            console.print(
                f"[yellow]⚠️  Spec not ready for execution.[/yellow]\n"
                f"[dim]Current stage: {stage}[/dim]\n"
                f"[dim]Required stage: approved_tasks[/dim]\n"
            )
            console.print("[cyan]Complete spec creation first:[/cyan]")
            console.print(f"  ios-spec-driven spec {feature_name}\n")
            raise click.Abort()
    except json.JSONDecodeError:
        console.print(f"[red]✗[/red] Invalid spec-state.json\n")
        raise click.Abort()

    console.print(
        Panel.fit(
            f"[bold blue]🚀 Execution Orchestrator[/bold blue]\n"
            f"[dim]Feature: {feature_name}[/dim]\n"
            f"[dim]Mode: {mode}[/dim]\n"
            f"[dim]IDE: {ide.title()}[/dim]",
            border_style="blue",
        )
    )

    # Generate instruction prompt for IDE
    instruction = f"""Implement {feature_name} feature.

Execution mode: {mode}

This will:
1. Load spec artifacts (requirements.md, design.md, tasks.md)
2. Execute tasks in dependency order
3. Run phase gates (build, test, traceability)
4. Handle any refinement loops
5. Verify implementation against specs

Spec location: {feature_specs_dir}

To start: Type "@execution-orchestrator" in your IDE and paste this instruction."""

    console.print("\n[bold cyan]📝 Instruction for IDE:[/bold cyan]\n")
    console.print(Panel(instruction, border_style="cyan"))

    console.print(
        "\n[bold green]✓[/bold green] Copy the instruction above and paste it"
    )
    console.print("into your IDE to invoke the execution-orchestrator.\n")

    console.print(f"[dim]Implementation will happen in:[/dim]")
    console.print(f"  {feature_specs_dir}\n")


if __name__ == "__main__":
    main()
