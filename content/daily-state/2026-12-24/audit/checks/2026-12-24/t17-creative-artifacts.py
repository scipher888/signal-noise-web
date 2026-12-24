import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-creative-artifacts', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI EIM-1 investigation', 'quote': "its agents' poetry, virtual wedding, and tiny language models"}


def check(ctx):
    return ctx.require('openai22', r'had written poetry.*trained several small language models', r'Players attended the wedding at a virtual lake', r'language models.*were extremely small')


if __name__ == '__main__':
    run_cli(CLAIM, check)
