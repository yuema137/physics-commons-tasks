"""Rebuild the paper's split of ttbar_pu200: 80,000 training, 10,000 validation and 10,000 test events (needs torch).

The public Acorn reader (tag colliderml-paper-gnn) uses torch's random_split on the sorted event ids after
torch.manual_seed(44). This gives exactly the published test list, so the other two lists follow. Output: paper_split.json
"""
import os
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import data_io as io_  # noqa: E402

split = io_.read_json(os.path.join(io_.HERE, "split.json"))
torch.manual_seed(44)
p = torch.randperm(100000).tolist()
train, val, test = (sorted(p[a:b]) for a, b in ((0, 80000), (80000, 90000), (90000, 100000)))
if test != split["test"]["event_ids"]:
    sys.exit("this torch version does not reproduce the published test list")
ours = set(split["validation"])
print("test list reproduced")
print("our validation events used by the paper for training:", len(ours & set(train)), "of", len(ours))
io_.write_json("paper_split.json", {"train": train, "validation": val, "test": test}, None)
