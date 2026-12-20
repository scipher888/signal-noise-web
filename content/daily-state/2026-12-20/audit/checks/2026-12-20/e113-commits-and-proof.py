import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-commits-and-proof', 'artifact': 'episode', 'type': 'opinion', 'story': 'BSD preprint', 'quote': 'A nearly nine-hundred-page manuscript on a Millennium Prize problem cannot be judged by GitHub commits or viral excitement'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'neither human mathematical peer review nor full Clay-level verification is established'), 'Editorial judgment about what evidence is sufficient.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
