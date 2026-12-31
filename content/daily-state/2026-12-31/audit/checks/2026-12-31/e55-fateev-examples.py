import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-fateev-examples', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': "citing Anthropic's April Claude Code npm leak and desktop fingerprinting"}


def check(ctx):
    return ctx.require('superalesha', r'hidden user fingerprinters in Claude Desktop', r'leaked 512,000 lines of Claude Code on npm in April')


if __name__ == '__main__':
    run_cli(CLAIM, check)
