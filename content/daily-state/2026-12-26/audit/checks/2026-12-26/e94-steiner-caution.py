import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-steiner-caution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multi-agent drift', 'quote': 'Charlie Steiner cautioned that play-acting can still activate goal-directed skills'}


def check(ctx):
    return ctx.require('multi', r'Charlie Steiner\d+d', r'nothing stopping play-acting bad behavior from activating goal-directed learned skills')


if __name__ == '__main__':
    run_cli(CLAIM, check)
