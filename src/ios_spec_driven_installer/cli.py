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
    type=click.Choice(["claude", "opencode", "trae", "agents"]),
    help="Target IDE (claude, opencode, trae, or agents)",
)
@click.option("--no-backup", is_flag=True, help="Skip backup of existing files")
@click.option("--force", is_flag=True, help="Force overwrite without confirmation")
def install(target_dir, ide, no_backup, force):
    """Install the toolkit to TARGET_DIR (default: current directory)

    This will install:
    - Skills (10 workflow + per-doc + per-spec skills)
    - Scripts (validation tools)
    - Guides (component format, PBT, parallel execution)
    - Config (IDE-specific configuration)

    Examples:
        ios-spec-driven install
        ios-spec-driven install --ide claude
        ios-spec-driven install --ide opencode
        ios-spec-driven install --ide trae
        ios-spec-driven install --ide agents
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
        console.print("  [3] Trae IDE")
        console.print("  [4] Agents (.agents/)")

        choice = click.prompt(
            "\nEnter your choice", type=click.IntRange(1, 4), default=1
        )
        ide_map = {1: "claude", 2: "opencode", 3: "trae", 4: "agents"}
        ide = ide_map[choice]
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
            # Backup contract: backup is performed AT MOST ONCE per install.
            # CLI takes responsibility for the backup so we can show a user-facing
            # message; install() then sees `backup=False` and skips its own backup.
            # If user passed --no-backup, neither side backs up.
            # Backup triggers on ANY existing config dir (not just toolkit-owned),
            # so user data is always preserved before overwriting.
            already_backed_up = False
            if not no_backup and installer.target_config_dir.exists():
                status.update("[bold yellow]📦 Backing up existing files...")
                backup_path = installer.backup()
                console.print(
                    f"[green]✓[/green] Backup created: [dim]{backup_path.name}[/dim]"
                )
                already_backed_up = True

            # Install: if CLI already backed up, mark force=True so install()
            # skips guardrail (data is safe in backup dir). install() handles
            # its own backup only if CLI did not.
            status.update("[bold green]📂 Copying files...")
            installer.install(
                force=force or already_backed_up,
                backup=not already_backed_up and not no_backup,
            )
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
    type=click.Choice(["claude", "opencode", "trae", "agents"]),
    default="claude",
    help="Target IDE",
)
@click.option("--force", is_flag=True, help="Force uninstall without confirmation")
def uninstall(target_dir, ide, force):
    """Uninstall the toolkit from TARGET_DIR

    This will remove:
    - .claude/ directory (Claude Code)
    - .opencode/ directory (OpenCode)
    - .trae/ directory (Trae IDE)
    - .agents/ directory (Agents)
    - Config files (.mcp.json, opencode.json, agents.json, .trae/trae.json)

    Examples:
        ios-spec-driven uninstall
        ios-spec-driven uninstall ~/MyiOSApp
        ios-spec-driven uninstall --ide trae --force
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
    type=click.Choice(["claude", "opencode", "trae", "agents"]),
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
            "Skills": "10+ workflow + per-doc + per-spec skills",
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
        config_dir_map = {"claude": ".claude", "opencode": ".opencode", "trae": ".trae", "agents": ".agents"}
        config_dir = config_dir_map.get(ide, ".trae")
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

    console.print("\n[bold cyan]Supported IDEs:[/bold cyan]")
    console.print("• Claude Code (--ide claude)")
    console.print("• OpenCode (--ide opencode)")
    console.print("• Trae IDE (--ide trae)")

    console.print("\n[bold cyan]Quick Start:[/bold cyan]")
    console.print("1. Install: [bold]ios-spec-driven install --ide trae[/bold]")
    console.print("2. Open project in Trae IDE")
    console.print("3. Enable SOLO mode and use Skills\n")


if __name__ == "__main__":
    main()
