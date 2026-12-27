import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-xfreeze-neon-claim', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok claims', 'quote': 'claimed Grok four point eight sits two point six points behind Gemini four Neon'}


def check(ctx):
    return ctx.require('xfreeze', r'@XFreeze: Grok 4\.8.*just 2\.6 points behind Google.s Gemini 4 Neon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
