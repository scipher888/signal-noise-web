import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-candor-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': "Supporters of Anthropic's reporting add that publishing risk downgrades and the unredacted memory dispute is an unusually candid signal"}


def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'It.s a costly integrity signal'), 'The comments praise disclosure generally; verify that the speakers specifically link both disclosures to unusual candor.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
