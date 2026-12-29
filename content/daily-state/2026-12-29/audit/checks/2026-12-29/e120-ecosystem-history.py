import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-ecosystem-history', 'artifact': 'episode', 'type': 'comparison', 'story': 'Developer boycott', 'quote': 'Historically, developer ecosystems shift slowly until friction meets credible substitutes, and then they move all at once.'}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'Replacing my Claude usage fully.*has been seamless'), 'One workflow report cannot establish a historical pattern.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
