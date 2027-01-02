import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-team-results', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': 'His team reports GAIA jumped from twenty-six point two percent in stock OpenClaw to thirty-nine point seven percent inside Odysseus and fifty-four point seven percent after training, with BrowseComp reaching thirty-five point three percent in four-bit and builds starting at five point eight gigabytes'}


def check(ctx):
    q = ctx.find('vishalsingh2972', r'The smallest GGUF version is just 5\.8 GB, plus a 350 MB adapter')
    return ctx.fail('vishalsingh2972', q, '5.8 GB is the smallest weights file, not the complete build with its required adapter.') if q else ctx.need('vishalsingh2972', q, 'Verify the benchmark breakdown and whether the minimum includes the adapter.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
