import typer
from pathlib import Path
from config import ensure_directories

from watcher import FileWatcher
from state import ClientStateDB
from uploader import FileUploader

app = typer.Typer(help="Enter directory path - watches a directory and uploads new files")
ensure_directories()

@app.command()
def watch(
    watch_dir: Path = typer.Option(
        ...,
        "--watch-dir",
        exists=True,
        file_okay=False,
        dir_okay=True,
        help="Directory to watch for file changes",
    ),
    server_url: str = typer.Option(
        "http://localhost:5000/upload",
        "--server-url",
        help="Upload server URL",
    ),
    poll_interval: float = typer.Option(
        5.0,
        "--poll-interval",
        min=1.0,
        help="Directory scan interval in seconds",
    ),
    ):
            # נירמול נתיב
        watch_dir = watch_dir.expanduser().resolve()

        typer.echo("Starting file upload client")
        typer.echo(f"Watching directory: {watch_dir}")
        typer.echo(f"Server URL: {server_url}")
        typer.echo(f"Poll interval: {poll_interval} seconds")
        typer.echo("-" * 50)

        # אתחול רכיבי המערכת
        state_db = ClientStateDB()
        uploader = FileUploader(server_url, state_db)
        watcher = FileWatcher(watch_dir, state_db, poll_interval)
        
        try:
            for files in watcher.watch():
                for file_path in files:
                    uploader.upload(file_path)
        except KeyboardInterrupt:
            typer.echo("\nClient stopped by user")


if __name__ == "__main__":
    app()