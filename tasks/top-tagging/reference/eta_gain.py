"""How much does the jet |eta| (a production-level difference between the samples, not substructure) add to a tagger?
Trains the simple-reference HistGBDT on the 10 jet observables with and without |eta|, writes both submissions."""
import json, os, sys
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simple_reference import feats, write  # noqa: E402
D, OUT = sys.argv[1], sys.argv[2]
Htr, Ntr, ytr = feats(os.path.join(D, "train.h5"), 400000)
Hte, Nte, yte = feats(os.path.join(D, "test.h5"))
np.savez(os.path.join(OUT, "hl_features_cache.npz"), Htr=Htr, Ntr=Ntr, ytr=ytr, Hte=Hte, Nte=Nte)
for name, Xtr, Xte in (("hl_bdt_seed1", Htr, Hte), ("hl_plus_abseta", np.c_[Htr, np.abs(Ntr[:, 1])], np.c_[Hte, np.abs(Nte[:, 1])])):
    clf = HistGradientBoostingClassifier(max_iter=500, learning_rate=0.1, max_leaf_nodes=63, early_stopping=True,
                                         validation_fraction=0.1, n_iter_no_change=20, random_state=1).fit(Xtr, ytr)
    write(OUT, name, clf.predict_proba(Xte)[:, 1], 400000, name)
    print(name, clf.n_iter_, flush=True)
