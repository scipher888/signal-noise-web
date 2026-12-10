import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-company-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'Report scope', 'quote': "OpenAI's own company-reported analysis of ChatGPT and Codex traffic from July 2026"}


def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')


if __name__ == '__main__':
    run_cli(CLAIM, check)
