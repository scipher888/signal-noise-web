import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-browsecomp', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'BrowseComp reaching thirty-five point three percent in four-bit'}


def check(ctx):
    return ctx.require('blueemi99', r'BrowseComp \(8\.0% -> 35\.3% in 4-bit\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
