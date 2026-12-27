import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-neon-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok claims', 'quote': 'Grok four point eight sits two point six points behind Gemini four Neon'}


def check(ctx):
    return ctx.require('xfreeze', r'Grok 4\.8.*just 2\.6 points behind Google.s Gemini 4 Neon on the Artificial Analysis Intelligence Index', note='Matches the preceding attributed claim only; not independently verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
