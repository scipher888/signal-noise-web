import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-mccandlish-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'Sam McCandlish notes METR did not observe agents trying to durably and strategically undermine human control'}


def check(ctx):
    return ctx.require('metr', r'The basic optimist case is pretty well summarized by Sam McCandlish', r'what METR didn’t see', r'They looked hard, but did not observe agents trying to durably and strategically undermine human control')


if __name__ == '__main__':
    run_cli(CLAIM, check)
