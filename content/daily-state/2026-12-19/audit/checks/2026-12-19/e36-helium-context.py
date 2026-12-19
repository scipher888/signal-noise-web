import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-helium-context', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Helium', 'quote': 'one-million-token context window'}


def check(ctx):
    return ctx.require('gemini', r'Helium is priced.*with a 1 million-token context window')


if __name__ == '__main__':
    run_cli(CLAIM, check)
