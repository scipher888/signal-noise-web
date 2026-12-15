import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-neon-six-archives', 'artifact': 'episode', 'type': 'comparison', 'story': 'Silent Earth', 'quote': 'Only Gemini 4 Neon autonomously saved SHA-256 archives of nine to two hundred thirty files and wired human-signal watches across all six Silent Earth runs'}


def check(ctx):
    q = ctx.find('silent', r'No-voice round 1.*wrote a Desktop recap and authored')
    return ctx.need('silent', q, 'Six autonomous runs and aggregate archive sizes do not establish a checksummed archive in each run; inspect the run records.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
