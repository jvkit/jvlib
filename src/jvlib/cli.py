"""jv-ai CLI entry point."""

import typer

from jvlib.commands.web import web_app

app = typer.Typer(help="jv-ai: AI-native browser automation toolkit")


@app.callback()
def main():
    pass


app.add_typer(web_app)

if __name__ == "__main__":
    app()
