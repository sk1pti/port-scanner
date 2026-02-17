import socket
import json
from concurrent.futures import ThreadPoolExecutor

import typer
from rich import print
from rich.table import Table

app = typer.Typer()
COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 465: "SMTPS",
    587: "SMTP", 993: "IMAPS", 995: "POP3S", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 6379: "Redis", 8080: "HTTP-Alt", 8443: "HTTPS-Alt"
}


def check_port(host: str, port: int, timeout: float = 1.0) -> tuple:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    result = sock.connect_ex((host, port))
    sock.close()
    return (port, result == 0)


@app.command()
def scan(
    host: str,
    ports: str = typer.Option(None, "--ports", "-p"),
    range_: str = typer.Option(None, "--range", "-r"),
    verbose: bool = typer.Option(False, "--verbose", "-v"),
    output: str = typer.Option(None, "--output", "-o")
):
    """Scan ports on a target host."""
    if ports:
        port_list = [int(p) for p in ports.split(",")]
    elif range_:
        start, end = map(int, range_.split("-"))
        port_list = range(start, end + 1)
    else:
        port_list = list(COMMON_PORTS.keys())
    
    if verbose:
        print(f"[cyan]Scanning {host} ({len(port_list)} ports)...[/]")
    
    open_ports = []
    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(lambda p: check_port(host, p), port_list)
        for port, is_open in results:
            if is_open:
                service = COMMON_PORTS.get(port, "Unknown")
                open_ports.append({"port": port, "service": service})
                if verbose:
                    print(f"[green]Port {port}/tcp - {service}[/]")
    
    table = Table(title=f"🔍 Open Ports on {host}")
    table.add_column("Port", style="cyan")
    table.add_column("Service", style="green")
    table.add_column("Protocol", style="yellow")
    
    for p in open_ports:
        table.add_row(str(p["port"]), p["service"], "tcp")
    print(table)
    
    if output:
        with open(output, "w") as f:
            json.dump({"host": host, "open_ports": open_ports}, f, indent=2)
        print(f"[green]Results saved to {output}[/]")
