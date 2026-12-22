import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-framework-thresholds', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'OpenAI notes GPT-Ada meets Critical cybersecurity and High bio and self-improvement thresholds'}


def check(ctx):
    return ctx.require('openai', r'GPT-Ada meets the Critical threshold for cybersecurity and the High thresholds for biological and chemical capabilities and AI self-improvement')


if __name__ == '__main__':
    run_cli(CLAIM, check)
