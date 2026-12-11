import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-angstrom-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'OpenAI said GPT-6.2 Astra matched deposited protein structures within a tenth of an angstrom on standard targets across its hundred-task CryoAnalysisBench test'}


def check(ctx):
    q = ctx.find('openai', r'On three standard specimens, Astra’s corrected half-map resolutions were within 0\.1 Å of the deposited resolutions')
    if q:
        return ctx.fail('openai', q, 'The 0.1 Å result is a resolution comparison on three specimens, not a structural match across 100 tasks.')
    return ctx.need('openai', None, 'Check the metric and scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
