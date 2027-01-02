import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-video-card', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': "In a New Year's Eve video and model card, he said two earlier bans over attempts to decrypt thinking tokens were followed by at least twelve more for alleged abusive behavior and recidivism"}


def check(ctx):
    q = ctx.find('blueemi99', r'After getting banned twice earlier.*at least a dozen more times.*abusive behavior.*recidivism')
    if q and ctx.absent('pewdiepie', r'OpenAI banned|recidivism|thinking tokens'):
        return ctx.fail('blueemi99', q, 'The video summary reports this; the supplied model card does not.')
    return ctx.need('blueemi99', q, 'Verify the original video date and both claimed venues.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
