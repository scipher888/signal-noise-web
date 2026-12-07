import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-commentator-positions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Writer study', 'quote': 'commentators Ramez Naam and Christian Catalini echoed the call on X for models that follow customer terms'}


def check(ctx):
    q = ctx.find('ramez', r'What customers want is good, reliable instruction following')
    if not q:
        return ctx.need('ramez', None, 'Verify Naam’s position.')
    c = ctx.find('ccatalini', r'a competitive market for intelligence will also supply software whose principles are yours')
    return ctx.need('ccatalini', c, 'Catalini discusses market choice and principles; whether that echoes a call to follow specific customer terms requires interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
