import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-friday-breakdown', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': "commentary turned to METR's Anthropic control report after Zvi Mowshowitz published a detailed Friday breakdown"}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'METR at Anthropic: The Control Report - by Zvi Mowshowitz'), 'The publication is identifiable; a subsequent shift in commentary needs chronological evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
