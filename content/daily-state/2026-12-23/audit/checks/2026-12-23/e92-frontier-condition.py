import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-frontier-condition', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Mistral Discovery', 'quote': 'as long as Mistral keeps matching frontier quality instead of coasting on anti-gatekeeping rhetoric'}


def check(ctx):
    return ctx.need(None, None, 'Editorial condition, not a sourced finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
