import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-weight-security', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'It says no frontier lab has strong enough security to stop a top-tier state actor from stealing model weights'}


def check(ctx):
    return ctx.require('anthropic', r'we don’t think any frontier model developer currently has strong enough security measures to stop the most sophisticated, well-resourced threat actors from stealing model weights', note='The primary wording describes sophisticated, well-resourced actors without specifying state actors.') if ctx.find('anthropic', r'state actors?.*?stealing model weights') else ctx.need('anthropic', ctx.find('anthropic', r'the most sophisticated, well-resourced threat actors from stealing model weights'), 'The primary wording does not specify state actors; the X paraphrase does.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
