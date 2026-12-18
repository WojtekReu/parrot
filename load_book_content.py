#!/usr/bin/env python
import asyncio
import logging
from pathlib import Path

import typer

from wing.config import settings
from wing.console_output import print_all_books
from wing.processing import load_book_content_cmd

logging.basicConfig(encoding='utf-8', level=settings.LOGGING_LEVEL)
logger = logging.getLogger(__name__)

USER_ID = 1  # FIXME: get user from settings


async def async_main(book_id: int | None, filename_path: Path):
    if not book_id:
        await print_all_books()
        book_id_input = input(f"Choose book number: ").strip()
        book_id = int(book_id_input)
    book = await load_book_content_cmd(filename_path, book_id, USER_ID)
    logger.info(f"Loaded whole book '{book.title}': {book.sentences_count} sentences.")


def main(
        book_id: int = typer.Option(
            default=None,
            help="ID of loaded book",
        ),
        filename_path: Path = typer.Argument(
            ...,
            help="Path to book content in raw text format",
        )
):
    """
    Load book content to database
    """
    asyncio.run(async_main(book_id, filename_path))


if __name__ == "__main__":
    typer.run(main)
