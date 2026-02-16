import requests
import json
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

# 🔑 Replace with your real API key
API_KEY = "acb9e6bd48bdf962510b1af2bbb47d2e"

console.print("\n[bold cyan]🌤 Weather Pro Dashboard[/bold cyan]\n", justify="center")

city = input("Enter city name: ")

url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

try:
    response = requests.get(url, params=params, timeout=5)
    print("Status Code:", response.status_code)
    print("Response Text:", response.text)
    response.raise_for_status()
    data = response.json()


    # Extract sections
    weather = data["weather"][0]
    main = data["main"]
    wind = data["wind"]

    table = Table(
        title=f"[bold magenta]Current Conditions in {city}[/bold magenta]",
        box=box.ROUNDED,
        expand=True
    )

    table.add_column("Parameter", style="cyan", justify="left")
    table.add_column("Value", style="yellow", justify="left")

    table.add_row("Condition", weather["description"].title())
    table.add_row("Temperature", f"{main['temp']}°C")
    table.add_row("Feels Like", f"{main['feels_like']}°C")
    table.add_row("Humidity", f"{main['humidity']}%")
    table.add_row("Pressure", f"{main['pressure']} hPa")
    table.add_row("Wind Speed", f"{wind['speed']} m/s")

    console.print(Panel(table, border_style="bright_blue", expand=True))

except requests.exceptions.HTTPError:
    console.print("[bold red]City not found or API key invalid.[/bold red]")

except requests.exceptions.RequestException as e:
    console.print(f"[bold red]Network Error:[/bold red] {e}")
print(json.dumps(response.json(), indent=4))
