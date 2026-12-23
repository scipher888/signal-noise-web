import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-brundage-comment', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'Miles Brundage noted safety observers are self-censoring so other labs will work with METR'}


def check(ctx):
    return ctx.require('miles_brundage', r'many people in AI safety/policy world are self-censoring.*don.t want to discourage other companies from working with METR')


if __name__ == '__main__':
    run_cli(CLAIM, check)
