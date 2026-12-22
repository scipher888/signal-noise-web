import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-throughput-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'OpenAI Voyager', 'quote': '5x average reference throughput'}


def check(ctx):
    q = ctx.find('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core')
    if q:
        return ctx.fail('openai', q, 'Reference comparison is for estimated throughput, not measured throughput.')
    return ctx.need('openai', None, 'Verify the type of throughput and reference baseline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
