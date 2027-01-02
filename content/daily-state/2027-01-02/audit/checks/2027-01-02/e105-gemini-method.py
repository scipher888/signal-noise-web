import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-gemini-method', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Commentary framing', 'quote': 'unresearched, weights-only'}


def check(ctx):
    return ctx.need(None, None, 'Need generation provenance to verify that no outside material or tools were used.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
