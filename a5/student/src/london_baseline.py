# Calculate the accuracy of a baseline that simply predicts "London" for every
#   example in the dev set.
# Hint: Make use of existing code.
# Your solution here should only be a few lines.

import argparse
import utils

argp = argparse.ArgumentParser()
argp.add_argument('--eval_corpus_path', default=None)
args = argp.parse_args()

total = len(open(args.eval_corpus_path).readlines())
print(utils.evaluate_places(args.eval_corpus_path, ["London"] * total))