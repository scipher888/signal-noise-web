import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-chip-gdpx', 'artifact': 'episode', 'type': 'comparison', 'story': 'Voyager', 'quote': "scoring thirty-seven point one on the chip-design portion of SemiAnalysis's GDPx benchmark versus fifteen point six for Claude Fable five point two"}


def check(ctx):
    return ctx.require('openai', r'chip design portion of GDPx.{0,140}benchmark developed by SemiAnalysis', r'GPT-Ada scores 37\.1 in persistent mode, more than twice Claude Fable 5\.2.s score of 15\.6')


if __name__ == '__main__':
    run_cli(CLAIM, check)
