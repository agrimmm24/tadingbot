import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import Optional
from src.client.binance_client import BinanceFuturesClient
from src.utils.logger import logger

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

def display_order_summary(response: dict):
    """Displays a clean summary of the order response using Rich."""
    table = Table(title="Order Response Details", show_header=True, header_style="bold magenta")
    table.add_column("Field", style="dim")
    table.add_column("Value")

    # Key fields to display
    fields = [
        "orderId", "symbol", "side", "type", 
        "origQty", "executedQty", "avgPrice", "status"
    ]

    for field in fields:
        val = response.get(field, "N/A")
        table.add_row(field, str(val))

    console.print(table)

@app.command()
def market(
    side: str = typer.Argument(..., help="BUY or SELL"),
    symbol: str = typer.Argument(..., help="Trading symbol (e.g., BTCUSDT)"),
    quantity: float = typer.Argument(..., help="Order quantity"),
):
    """Place a MARKET order."""
    try:
        client = BinanceFuturesClient()
        with console.status("[bold green]Placing Market Order...") as status:
            response = client.place_order(symbol, side, "MARKET", quantity)
        
        console.print(Panel(f"[bold green]Success![/] Market {side} order for {symbol} placed.", title="Order Status"))
        display_order_summary(response)
    
    except Exception as e:
        console.print(Panel(f"[bold red]Error:[/] {str(e)}", title="Failure"))

@app.command()
def limit(
    side: str = typer.Argument(..., help="BUY or SELL"),
    symbol: str = typer.Argument(..., help="Trading symbol (e.g., BTCUSDT)"),
    quantity: float = typer.Argument(..., help="Order quantity"),
    price: float = typer.Option(..., "--price", "-p", help="Limit price"),
):
    """Place a LIMIT order."""
    try:
        client = BinanceFuturesClient()
        with console.status("[bold green]Placing Limit Order...") as status:
            response = client.place_order(symbol, side, "LIMIT", quantity, price)
        
        console.print(Panel(f"[bold green]Success![/] Limit {side} order for {symbol} @ {price} placed.", title="Order Status"))
        display_order_summary(response)
    
    except Exception as e:
        console.print(Panel(f"[bold red]Error:[/] {str(e)}", title="Failure"))

if __name__ == "__main__":
    app()
