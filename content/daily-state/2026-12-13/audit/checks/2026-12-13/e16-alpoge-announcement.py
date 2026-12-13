import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-alpoge-announcement', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'On December 7th, Anthropic researcher Levent Alpoge announced that he and a colleague had used Claude to solve several of the same conjectures'}


def check(ctx):
    q = ctx.find('hn', r'on December 7, 2026, Levent Alpöge announced that he and a colleague had used Claude to obtain results on several of the problems treated here')
    return ctx.need('hn', q, 'Verify that the original announcement claimed solutions, not just results, and confirm the affiliation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
