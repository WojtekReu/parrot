#!/usr/bin/env python3

"""
Everything imported and defined in this file will be available in the shell.
"""

import asyncio

from ptpython.repl import embed

from wing.db.session import SessionLocal, engine
from wing.models import *


async def setup():
    try:
        async with SessionLocal() as session:
            globals()["session"] = session
            await embed(
                globals=globals(),
                return_asyncio_coroutine=True,
                patch_stdout=True,
            )
    except EOFError:
        pass
    finally:
        await engine.dispose()


def main():
    asyncio.run(setup())


if __name__ == "__main__":
    main()
