import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-human-authoring', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': 'Bret Taylor argues that programming languages themselves are still built for lone human writers'}


def check(ctx):
    q = ctx.find('btaylor2', r'Traditional programming languages were designed for the ergonomics of human authors')
    if q:
        return ctx.fail('btaylor2', q, 'Taylor says human authors, not lone human authors; the source contrasts humans with agents, not solo with collaborative writing.')
    return ctx.need('btaylor2', None, 'Locate Taylor’s claim about traditional languages.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
