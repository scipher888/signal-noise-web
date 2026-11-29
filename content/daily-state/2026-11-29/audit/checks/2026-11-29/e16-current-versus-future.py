import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-current-versus-future', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic audit', 'quote': "driven largely by Anthropic's extensive use of AI to do its own research"}


def check(ctx):
    return ctx.support_or_contradict('furkangozukara', r'most of Anthropic.s (?:further|projected|future) speedup comes from .*extensive use of AI to do R(?:&amp;|&)D', r'most of Anthropic.s current speedup comes from .*extensive use of AI to do R(?:&amp;|&)D', 'In context the modifier attaches to the projected further acceleration; the cited explanation concerns current speedup.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
