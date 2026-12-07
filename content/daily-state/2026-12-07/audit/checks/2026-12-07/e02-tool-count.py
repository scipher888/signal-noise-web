import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-tool-count', 'artifact': 'episode', 'type': 'number', 'story': 'Freehand', 'quote': 'twenty-tool'}


def check(ctx):
    return ctx.support_or_contradict('freehand', r'twenty tools each|20 built-in tools each', r'Codex exposes 23 callable entry points.*Gemini CLI enables 16 built-in tools.*Claude Code enables 22 built-in tools', 'The audited first-party inventories differ.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
