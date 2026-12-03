import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-disclosures-to-agencies', 'artifact': 'episode', 'type': 'attribution', 'story': 'Public review', 'quote': 'American AI companies disclosed mathematical findings to federal cyber agencies affecting some cryptography in use today'}


def check(ctx):
    return ctx.require('pqc', r'latest generation of SI models.*previously unsolved problems in the field of mathematics', r'American SI companies have disclosed discoveries that impact the security of some cryptography currently in use', r'Our current assessment, in consultation with these technology companies', note='The disclosure is reported in the joint agencies’ account of their consultation with the companies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
