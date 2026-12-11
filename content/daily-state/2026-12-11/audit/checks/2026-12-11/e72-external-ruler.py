import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-external-ruler', 'artifact': 'episode', 'type': 'opinion', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'In structural biology, physics and deposited atomic maps give an unbending external ruler.'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'outputs are graded against an expert-produced structure'), 'The source describes a benchmark comparator; unbending is an editorial metaphor.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
