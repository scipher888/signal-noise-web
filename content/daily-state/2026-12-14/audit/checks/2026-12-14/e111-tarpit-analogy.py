import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-tarpit-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Tracebit game traps', 'quote': 'Luring an attacking agent into an impossible dungeon works for the same reason classic network tarpits slowed down early internet worms'}


def check(ctx):
    return ctx.need('nethack', ctx.find('nethack', r'NetHack.s impossible third level wasted AI agents'), 'The result does not establish a shared causal mechanism with historical tarpits.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
