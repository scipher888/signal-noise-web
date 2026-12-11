import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-angstrom-number', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'within a tenth of an angstrom'}


def check(ctx):
    q = ctx.find('openai', r'corrected half-map resolutions were within 0\.1 Å of the deposited resolutions')
    if q and ctx.art_has(r'matched deposited protein structures within a tenth of an angstrom'):
        return ctx.fail('openai', q, 'The numeral matches, but the artifact assigns it to structural agreement rather than resolution.')
    return ctx.require('openai', r'corrected half-map resolutions were within 0\.1 Å of the deposited resolutions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
