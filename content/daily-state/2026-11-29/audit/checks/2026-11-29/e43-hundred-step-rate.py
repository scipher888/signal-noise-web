import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-hundred-step-rate', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': '22.7 percent, nearly 23 percent, after a hundred steps'}


def check(ctx):
    return ctx.require('uk2', r'(?:22\.7%.*100 (?:steps|rewrites)|100 (?:steps|rewrites).*22\.7%)', note='Rounded 23% does not determine the exact endpoint or budget.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
