import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-chubby-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'commentator Chubby noted Gemini four led ten of twelve suites, spotted a likely causal variant in an unsolved newborn genome, and caught twenty-three of thirty planted prescription errors, arguing Google leads comfortably'}


def check(ctx):
    q = ctx.find('kimmonismus', r'topped 10 of 12 medical benchmarks and identified a potentially diagnostic genetic variant in a newborn whose case had remained unsolved')
    return ctx.fail('kimmonismus', q, 'Potentially diagnostic is weaker than likely causal; the paraphrase strengthens the attributed claim.') if q else ctx.need('kimmonismus', None, 'Check the wording of the variant claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
