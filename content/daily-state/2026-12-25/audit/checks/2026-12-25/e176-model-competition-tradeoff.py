import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e176-model-competition-tradeoff', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia pivot', 'quote': "Competing in models, though, walks a narrow tightrope between helping enterprise buyers customize AI and antagonizing the frontier labs writing Nvidia's largest checks"}


def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'partially competing with the frontier labs that are also its biggest customers'), 'The predicted customer reaction is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
