import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-blunt-refusals', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'blunt complexity-math refusals cripple legitimate research and defense while doing nothing to constrain uncensored models running on local hardware'}


def check(ctx):
    return ctx.need('superalesha2', ctx.find('superalesha2', r'Open weights models on your own computer cannot be remotely censored like this'), 'The stated impact on legitimate research and defense is an editorial assessment, not measured here.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
