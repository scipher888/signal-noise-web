import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-overall-margin', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Gemini medical benchmarks', 'quote': 'the overall 12-suite margin was not statistically significant'}


def check(ctx):
    q = ctx.find('gemini4', r'Against Opus 5\.5, Neon won 11 of 12 benchmarks, yet its overall margin was not statistically significant')
    return ctx.fail('gemini4', q, 'In context this substitutes the Gemini family for Neon; the test was for Neon versus Opus 5.5.') if q else ctx.need('gemini4', None, 'Need the exact comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
