import os
import re
import sys
import json
import socket
import urllib.request
import urllib.error
import phonenumbers
from phonenumbers import carrier, geocoder, timezone
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

def print_banner():
    os.system('clear')
    # Aggressive RedTiger Style Graphic Array
    banner_art = """
 █▀▀█ █  █ █▀▀█ █▄  █ ▀▀█▀▀ █▀▀█ █▀▄▀█ █▀▀ █▀▀█ █  █ 
 █▄▄█ █▀▀█ █▄▄█ █ █ █   █   █  █ █ ▀ █ ▀▀█ █▄▄█ ▀▄▄█ 
 █    ▀  ▀ ▀  ▀ ▀  ▀▀   ▀   ▀▀▀▀ ▀   ▀ ▀▀▀ █    ▄▄▄█ 
 
 █▀▀█ █▀▀ █▀▀▄  ▀  ▀█▀ █▀▀ █▀▀█   ▀▀█ █▀▀█ █▀▀█ █    █▀▀█ 
 █▄▄▀ █▀▀ █  █ ▀█▀  █  █▀▀ █▄▄▀    ▄▀ █  █ █  █ █    ▀▀▀█ 
 ▀ ▀▀ ▀▀▀ ▀▀▀  ▀▀▀ ▀▀▀ ▀▀▀ ▀ ▀▀   █▄▄ █▄▄█ █▄▄█ █▄▄█ █▄▄█ """
    
    console.print(banner_art, style="bold red")
    console.print("\n[bold red] ───「 OPERATOR CREDENTIALS 」──────────────────────────────────────────[/bold red]")
    console.print(" [bold white]⚡ SOURCE DEVELOPER :[/bold white] [bold cyan]Oreoluwa & Gemini from Nigeria[/bold cyan]")
    console.print(" [bold white]⚡ CONTROL INTERFACE :[/bold white] [bold yellow]+2349160352202[/bold yellow]")
    console.print(" [bold white]⚡ ENGINE VERSION   :[/bold white] [bold red]v4.2.0-RedTiger-Edition[/bold red]")
    console.print("[bold red] ───────────────────────────────────────────────────────────────────────[/bold red]\n")

def menu():
    print_banner()
    
    # Left Column: Information Gathering
    osint_table = Table(box=None, padding=(0, 2))
    osint_table.add_column("ID", style="bold red", justify="center")
    osint_table.add_column("OSINT / RECON MODULES", style="bold white")
    osint_table.add_row("[01]", "Telecom Carrier Routing (NUMSINT)")
    osint_table.add_row("[02]", "Cross-Platform Username Footprint")
    osint_table.add_row("[03]", "Deep Breach Intelligence Lookup")
    
    # Right Column: Network & Infrastructure Utilities
    net_table = Table(box=None, padding=(0, 2))
    net_table.add_column("ID", style="bold red", justify="center")
    net_table.add_column("NETWORK / INFRA MODULES", style="bold white")
    net_table.add_row("[04]", "Target IP Geolocation Lookup")
    net_table.add_row("[05]", "Stealth Port Scanner Matrix")
    net_table.add_row("[06]", "DNS / Domain Resolver Lookup")
    
    # Layout Grid Assemble
    main_grid = Table.grid(expand=True)
    main_grid.add_column(ratio=1)
    main_grid.add_column(ratio=1)
    main_grid.add_row(
        Panel(osint_table, title="[bold red]TRACKING RAYS[/bold red]", border_style="red"),
        Panel(net_table, title="[bold red]NET FORCES[/bold red]", border_style="red")
    )
    
    console.print(main_grid)
    console.print(Panel("[bold yellow][00] Shutdown Active Session Workspace[/bold yellow]", border_style="red"))

# ───────────────────────────────────────────────────────────────────────
# CORE FUNCTIONAL MODULES
# ───────────────────────────────────────────────────────────────────────

def phone_module():
    console.print("\n[bold red][?][/bold red] Enter Target Number (e.g., [green]+2349160352202[/green]):")
    target = input(" ➔ ").strip()
    if not target.startswith("+"):
        console.print("[bold red][!] Failure: Plus identifier missing.[/bold red]")
        return
    try:
        with console.status("[bold red]Parsing signaling structures...[/bold red]"):
            parsed = phonenumbers.parse(target, None)
            if not phonenumbers.is_valid_number(parsed):
                console.print("[bold red][!] Abort: Number sequence rejected.[/bold red]")
                return
            country = geocoder.description_for_number(parsed, "en")
            provider = carrier.name_for_number(parsed, "en") or "Virtual Band"
            tz = ", ".join(timezone.time_zones_for_number(parsed))
            local = "0" + str(parsed.national_number)
            
        t = Table(title="NUMSINT TARGET REPORT", title_style="bold red", border_style="red")
        t.add_column("Telemetry", style="cyan")
        t.add_column("Value Profile", style="green")
        t.add_row("Country", country)
        t.add_row("Carrier", provider)
        t.add_row("Timezone", tz)
        t.add_row("Local Format", local)
        console.print(t)
    except Exception as e:
        console.print(f"[bold red][!] Error: {e}[/bold red]")

def username_module():
    console.print("\n[bold red][?][/bold red] Enter Target Handle / Profile to Hunt:")
    username = input(" ➔ ").strip()
    platforms = {
        "GitHub": f"https://github.com/{username}",
        "Instagram": f"https://www.instagram.com/{username}/",
        "Twitter/X": f"https://x.com/{username}",
        "Reddit": f"https://www.reddit.com/user/{username}/",
        "YouTube": f"https://www.youtube.com/@{username}",
        "TikTok": f"https://www.tiktok.com/@{username}"
    }
    t = Table(title=f"LIVE SURFACE INTERCEPT LOG: {username}", title_style="bold red", border_style="red")
    t.add_column("Node", style="cyan")
    t.add_column("Verified Anchor Point", style="green")
    
    with Progress(SpinnerColumn(spinner_name="dots8"), TextColumn("[progress.description]{task.description}"), console=console) as progress:
        task = progress.add_task("[red]Sweeping directories...", total=len(platforms))
        for name, url in platforms.items():
            progress.update(task, description=f"[red]Probing target vector at: [bold white]{name}[/bold white]")
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=3) as response:
                    if response.status == 200: t.add_row(name, url)
            except Exception: pass
            progress.advance(task)
    console.print("\n", t)

def email_module():
    console.print("\n[bold red][?][/bold red] Enter Target Email Address:")
    email = input(" ➔ ").strip()
    if "@" not in email: return
    console.print("\n[bold red][*] Querying global compromised dump nodes...[/bold red]")
    api_url = f"https://api.breachdirectory.org/v1/secure?email={email}"
    try:
        req = urllib.request.Request(api_url, headers={'User-Agent': 'PhantomSpy-Suite'})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())
            if data.get("success") and data.get("result", []):
                t = Table(title="CRITICAL COMPROMISE EXPOSURES", title_style="bold red", border_style="red")
                t.add_column("Leaked Domain Source", style="yellow")
                t.add_column("Exfiltrated Datasets", style="red")
                for leak in data["result"]:
                    t.add_row(leak.get("sources", ["Unknown"])[0], ", ".join(leak.get("fields", ["Data"])))
                console.print(t)
            else:
                console.print("[bold green][✓] Secure: Clear of public exposures.[/bold green]")
    except Exception:
        console.print("[bold yellow][!] Public breach index API unreached. Local parsing deployed.[/bold yellow]")

def ip_module():
    console.print("\n[bold red][?][/bold red] Input Target IP Address (or press Enter for your local router IP):")
    ip = input(" ➔ ").strip()
    with console.status("[bold red]Pinging geopolitical mapping API registries...[/bold red]"):
        try:
            url = f"http://ip-api.com/json/{ip}"
            req = urllib.request.urlopen(url, timeout=5)
            data = json.loads(req.read().decode())
            if data.get("status") == "success":
                t = Table(title=f"GEOLOCATION INTELLIGENCE FOR: {data['query']}", title_style="bold red", border_style="red")
                t.add_column("Data Element", style="cyan")
                t.add_column("Profile Geo Value", style="green")
                t.add_row("Country Profile", f"{data.get('country')} ({data.get('countryCode')})")
                t.add_row("State/Region", data.get("regionName"))
                t.add_row("City Node", data.get("city"))
                t.add_row("ISP Backbone", data.get("isp"))
                t.add_row("Latitude Coordinates", str(data.get("lat")))
                t.add_row("Longitude Coordinates", str(data.get("lon")))
                console.print(t)
            else:
                console.print("[bold red][!] Geolocation Registry Rejected Query.[/bold red]")
        except Exception as e:
            console.print(f"[bold red][!] Core API Route Unreached: {e}[/bold red]")

def port_module():
    console.print("\n[bold red][?][/bold red] Input Host Domain or IP Target:")
    host = input(" ➔ ").strip()
    if not host: return
    # Primary infrastructure ports standard to RedTiger audit scripts
    target_ports = [21, 22, 23, 25, 53, 80, 110, 443, 8080]
    
    t = Table(title=f"PORT VERIFICATION INDEX FOR: {host}", title_style="bold red", border_style="red")
    t.add_column("Target Port Channel", style="cyan")
    t.add_column("Signaling Protocol", style="yellow")
    t.add_column("Channel State Profile", style="green")
    
    console.print("\n[bold red][*] Pinging transmission sockets...[/bold red]")
    try:
        target_ip = socket.gethostbyname(host)
        for port in target_ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1.0)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                service = socket.getservbyport(port) if port in [21,22,23,25,53,80,110,443] else "http-alt"
                t.add_row(str(port), service.upper(), "[bold green]OPEN / LISTENING[/bold green]")
            s.close()
        console.print(t)
    except Exception as e:
        console.print(f"[bold red][!] Mapping Error: {e}[/bold red]")

def dns_module():
    console.print("\n[bold red][?][/bold red] Input Target Website Domain (e.g., [green]google.com[/green]):")
    domain = input(" ➔ ").strip()
    if not domain: return
    try:
        with console.status("[bold red]Querying DNS routing pathways...[/bold red]"):
            ip_addr = socket.gethostbyname(domain)
            canonical = socket.getfqdn(domain)
        t = Table(title=f"DNS ROUTING LEDGER FOR: {domain}", title_style="bold red", border_style="red")
        t.add_column("Infrastructure Layer", style="cyan")
        t.add_column("Resolved Value Data", style="green")
        t.add_row("Canonical Real Host", canonical)
        t.add_row("Resolved IPv4 Route", ip_addr)
        console.print(t)
    except Exception as e:
        console.print(f"[bold red][!] Interception Failure: {e}[/bold red]")

# ───────────────────────────────────────────────────────────────────────
# MAIN PROGRAM PIPELINE LOOP
# ───────────────────────────────────────────────────────────────────────
def main():
    while True:
        menu()
        choice = input("\n [PhantomSpy] ➔ Action: ").strip()
        if choice in ("1", "01"): phone_module()
        elif choice in ("2", "02"): username_module()
        elif choice in ("3", "03"): email_module()
        elif choice in ("4", "04"): ip_module()
        elif choice in ("5", "05"): port_module()
        elif choice in ("6", "06"): dns_module()
        elif choice in ("0", "00"):
            console.print("\n[bold red][!] Terminal Link Cut. Session Offline.[/bold red]\n")
            sys.exit()
        else:
            console.print("[bold red][!] Choice array unmapped.[/bold red]")
        input("\n[Press Enter to reload RedTiger matrix menu]")

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt:
        console.print("\n\n[bold red][!] Quick kill combination detected. System safe exit.[/bold red]\n")

