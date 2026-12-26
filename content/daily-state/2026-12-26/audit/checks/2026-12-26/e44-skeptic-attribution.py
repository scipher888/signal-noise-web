import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-skeptic-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ling-3.3-flash', 'quote': "Skeptics note Sojal's frontier comparison is unverified and absent from the model card"}


def check(ctx):
    return ctx.need('0x0sojalsec', ctx.find('0x0sojalsec', r'frontier superiority claim is poster-attributed, not independently verified'), 'The scan provides the caveat but does not identify skeptics making both points.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
