import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-standard-target-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'on standard targets'}


def check(ctx):
    return ctx.require('openai', r'On three standard specimens, Astra’s corrected half-map resolutions were within 0\.1 Å')


if __name__ == '__main__':
    run_cli(CLAIM, check)
