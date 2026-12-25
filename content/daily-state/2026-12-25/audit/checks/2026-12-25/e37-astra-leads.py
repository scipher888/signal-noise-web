import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-astra-leads', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind medical preprint', 'quote': 'GPT-6 Astra led HealthBench Professional and AMIE Multimodal'}


def check(ctx):
    return ctx.require('gemini4', r'GPT-6 Astra held narrow leads on HealthBench Professional and AMIE Multimodal')


if __name__ == '__main__':
    run_cli(CLAIM, check)
