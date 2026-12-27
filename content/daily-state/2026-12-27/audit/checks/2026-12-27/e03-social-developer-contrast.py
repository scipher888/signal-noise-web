import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-social-developer-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia strategy', 'quote': "X reactions colliding with developer reality on Nvidia's open-model and chip-rental push"}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'I saw this firsthand.*benchmarked Mistral 5 Flash and Nano'), 'The sources show reactions and developer testing; the characterization of a collision requires judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
