import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-engine-agents', 'artifact': 'episode', 'type': 'number', 'story': 'Voyager', 'quote': 'Roughly seventy GPT-Ada agents also built a safe-Rust JavaScript engine in two days'}


def check(ctx):
    q = ctx.find('openai', r'In two days, a fleet of ~70 GPT-Ada agents at a time collaborated.{0,100}to build jillclimb')
    if q:
        return ctx.fail('openai', q, 'Approximately 70 is the concurrent fleet size, not a total count.')
    return ctx.need('openai', None, 'Verify the count, timing, and language constraint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
