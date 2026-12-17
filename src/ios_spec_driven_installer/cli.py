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

IDE_NAMES = ("claude", "opencode", "trae", "agents")
IDE_NUMBERS = {"1": "claude", "2": "opencode", "3": "trae", "4": "agents"}
IDE_CHOICES = [*IDE_NAMES, *IDE_NUMBERS, "all"]


def _normalize_ides(ides):
    """Expand 'all' and the numbers 1-4 to IDE names, de-duplicated in order."""
    out = []
    for ide in ides or ():
        for name in IDE_NAMES if ide == "all" else (IDE_NUMBERS.get(ide, ide),):
            if name not in out:
                out.append(name)
    return out


def _pick_ides_interactive(title, default="1"):
    """Ask for IDEs by number: one number, or several comma-separated (e.g. 1,2)."""
    console.print(f"\n[bold cyan]? {title}:[/bold cyan]")
    console.print("  [1] Claude Code")
    console.print("  [2] OpenCode")
    console.print("  [3] Trae IDE")
    console.print("  [4] Agents (.agents/)")
    while True:
        choice = click.prompt("\nEnter one or more choices, comma-separated", default=default)
        picked = [c.strip() for c in choice.split(",") if c.strip()]
        if picked and all(c in IDE_NUMBERS for c in picked):
            ides = _normalize_ides(picked)
            console.print(f"\n[green]✓[/green] Selected: {', '.join(i.title() for i in ides)}\n")
            return ides
        console.print("[red]Enter numbers from 1 to 4, e.g. 1,2[/red]")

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
    "ides",
    multiple=True,
    type=click.Choice(IDE_CHOICES),
    help="Target IDE by name or number (1=claude, 2=opencode, 3=trae, 4=agents), or all; repeat to install for several",
)
@click.option("--force", is_flag=True, help="Update an existing installation without confirmation")
def install(target_dir, ides, force):
    """Install or update the toolkit in TARGET_DIR (default: current directory)

    This will install:
    - Skills (mobile-spec entry point, 8 mobile-* spec steps, design, research, SwiftUI and Compose skills)
    - Config (IDE-specific configuration)

    An update replaces each toolkit skill in place, removes skills the
    toolkit no longer ships, and keeps your own skills and the Project
    facts section of CLAUDE.md / AGENTS.md.

    Examples:
        ios-spec-driven install
        ios-spec-driven install --ide claude
        ios-spec-driven install --ide 1 --ide 2
        ios-spec-driven install --ide all
        ios-spec-driven install ~/MyiOSApp
    """

    console.print(
        Panel.fit(
            "[bold blue]🚀 iOS Spec-Driven Toolkit Installer[/bold blue]\n"
            f"[dim]Version {__version__}[/dim]",
            border_style="blue",
        )
    )

    # Interactive IDE selection if not provided: type one number (1) or several, comma-separated (1,2)
    if not ides:
        ides = _pick_ides_interactive("Select target IDEs")

    ides = _normalize_ides(ides)
    target_path = Path(target_dir).resolve()
    installers = [Installer(target_path, ide=ide) for ide in ides]

    try:
        installed = [i.ide for i in installers if i.is_installed()]
        if installed and not force:
            console.print(
                f"\n[yellow]⚠️  Toolkit already installed for {', '.join(installed)} in:[/yellow] {target_path}"
            )
            if not click.confirm("Update existing installation?", default=False):
                console.print("[yellow]Installation cancelled[/yellow]")
                return

        console.print(f"\n[cyan]Installing to:[/cyan] {target_path}\n")

        for installer in installers:
            with console.status(f"[bold green]📂 Installing {installer.ide}..."):
                installer.install()
            console.print(f"[green]✓[/green] {installer.ide}: files copied")

            if installer.validate():
                console.print(f"[green]✓[/green] {installer.ide}: validation passed")
            else:
                console.print(f"[red]✗[/red] {installer.ide}: validation failed")
                console.print(
                    "\n[red]Installation incomplete. Please check the error messages above.[/red]"
                )
                return

        # Success message
        console.print("\n[bold green]✅ Installation complete![/bold green]\n")

        # Show what was installed
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("IDE", style="cyan")
        table.add_column("Component", style="cyan")
        table.add_column("Status", justify="center")

        for installer in installers:
            for name, ok in installer.get_installed_components().items():
                status_icon = "[green]✓[/green]" if ok else "[red]✗[/red]"
                table.add_row(installer.ide, name, status_icon)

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
    "ides",
    multiple=True,
    type=click.Choice(IDE_CHOICES),
    help="Target IDE by name or number (1=claude, 2=opencode, 3=trae, 4=agents), or all; repeat for several. Without it, choose by number interactively",
)
@click.option("--force", is_flag=True, help="Force uninstall without confirmation")
def uninstall(target_dir, ides, force):
    """Uninstall the toolkit from TARGET_DIR

    Removes only what the installer generated:
    - The toolkit's skills (your own skills stay)
    - Config files still identical to the template (settings.json,
      settings.local.json, opencode.json, agents.json, .trae/trae.json)
    - The toolkit block of CLAUDE.md / AGENTS.md (Project facts you filled stay)
    - The config dir, only if nothing else is left in it

    Examples:
        ios-spec-driven uninstall
        ios-spec-driven uninstall ~/MyiOSApp
        ios-spec-driven uninstall --ide trae --force
        ios-spec-driven uninstall --ide all --force
    """

    console.print("[bold red]🗑️  iOS Spec-Driven Toolkit Uninstaller[/bold red]\n")

    target_path = Path(target_dir).resolve()
    installers = [Installer(target_path, ide=name) for name in _normalize_ides(ides)] if ides else [
        Installer(target_path, ide=name) for name in IDE_NAMES
    ]
    present = [i for i in installers if i.is_installed()]
    if not present:
        console.print(f"[yellow]Toolkit is not installed in:[/yellow] {target_path}")
        return

    if not ides:
        numbers = {name: str(n) for n, name in IDE_NUMBERS.items()}
        default = ",".join(numbers[i.ide] for i in present)
        picked = _pick_ides_interactive("Select target IDEs to uninstall", default=default)
        present = [Installer(target_path, ide=name) for name in picked if Installer(target_path, ide=name).is_installed()]
        if not present:
            console.print(f"[yellow]Toolkit is not installed in:[/yellow] {target_path}")
            return

    if not force:
        console.print(
            f"[yellow]This will remove the toolkit for {', '.join(i.ide for i in present)} from:[/yellow] {target_path}\n"
        )
        if not click.confirm("Are you sure?", default=False):
            console.print("[yellow]Uninstall cancelled[/yellow]")
            return

    try:
        kept = []
        for installer in present:
            with console.status(f"[bold red]Removing {installer.ide} files..."):
                for path in installer.uninstall():
                    if path not in kept:
                        kept.append(path)
            console.print(f"[green]✓[/green] {installer.ide}: removed")

        console.print("\n[green]✅ Uninstall complete![/green]")
        console.print(f"[dim]Removed from: {target_path}[/dim]\n")
        for path in kept:
            console.print(f"[yellow]Kept (changed after install):[/yellow] {path.relative_to(target_path)}")

    except Exception as e:
        console.print(f"\n[bold red]❌ Uninstall failed:[/bold red] {e}")
        raise click.Abort()


@main.command()
@click.argument("target_dir", type=click.Path(), default=".")
@click.option(
    "--ide",
    "ides",
    multiple=True,
    type=click.Choice(IDE_CHOICES),
    help="Target IDE by name or number (1=claude, 2=opencode, 3=trae, 4=agents), or all; repeat for several. Without it, all four are checked",
)
def status(target_dir, ides):
    """Check installation status in TARGET_DIR

    Shows which components are installed and their status, per IDE.
    Without --ide, all four IDEs are checked.

    Examples:
        ios-spec-driven status
        ios-spec-driven status ~/MyiOSApp
        ios-spec-driven status --ide 2
    """

    target_path = Path(target_dir).resolve()
    names = _normalize_ides(ides) or list(IDE_NAMES)
    config_dir_map = {"claude": ".claude", "opencode": ".opencode", "trae": ".trae", "agents": ".agents"}

    for ide in names:
        installer = Installer(target_path, ide=ide)
        console.print(f"\n[cyan]Checking installation in:[/cyan] {target_path}")
        console.print(f"[dim]IDE: {ide.title()}[/dim]\n")

        if installer.is_installed():
            console.print("[green]✓[/green] Toolkit is installed\n")

            table = Table(show_header=True, header_style="bold cyan")
            table.add_column("Component", style="cyan")
            table.add_column("Status", justify="center")
            table.add_column("Details", style="dim")

            components = installer.get_installed_components()
            details = {
                "Skills": "28 skills: mobile-spec chain, design, Figma, SwiftUI, Compose",
                "Workflow Skills": "mobile-prd, master-swiftui-architecture, project-recon entry points",
                "Config": "IDE settings",
            }

            for name, installed in components.items():
                status_icon = "[green]✓[/green]" if installed else "[red]✗[/red]"
                detail = details.get(name, "")
                table.add_row(name, status_icon, detail)

            console.print(table)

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
    console.print("• 27 Skills (mobile-spec, mobile-prd … mobile-roadmap, mobile-onboarding, mobile-app-imagery, mobile-ui-master, master-swiftui-architecture, android-compose-architect, master-android-architecture, ...)")
    console.print("• iOS spec chain (mobile-prd → mobile-roadmap, checked by mobile-trace)")

    console.print("\n[bold cyan]Features:[/bold cyan]")
    console.print(
        "• Complete traceability chain (MKT → F → SCR → WF → FL → FR → PH)"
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
    console.print("• Agents (--ide agents)")

    console.print("\n[bold cyan]Quick Start:[/bold cyan]")
    console.print("1. Install: [bold]ios-spec-driven install --ide trae[/bold]")
    console.print("2. Open project in Trae IDE")
    console.print("3. Enable SOLO mode and use Skills\n")


if __name__ == "__main__":
    main()
